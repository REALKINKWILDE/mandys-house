#!/usr/bin/env python3
"""Shared polite-HTTP helpers for the local research scrapers.

Every request identifies itself honestly, checks robots.txt for its origin,
respects Crawl-delay, spaces requests per host, honours Retry-After on 429/503
(and retries transient 5xx/network errors with exponential backoff), and uses
the same settings for both the urllib and curl fetch paths.
"""
import email.utils
import subprocess
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from urllib.parse import urlparse
from urllib.robotparser import RobotFileParser

USER_AGENT = (
    "MandyHouseResearchBot/1.0 "
    "(+https://mandys.house/about/; research archive; contact info@mandys.house)"
)
BOT_TOKEN = "MandyHouseResearchBot"
ROBOTS_TIMEOUT = 20
DEFAULT_TIMEOUT = 60
DEFAULT_MAX_RETRIES = 2
BACKOFF_BASE = 1.0
MAX_RETRY_AFTER = 300.0
RETRY_STATUSES = {429, 500, 502, 503, 504}


class ScrapeError(RuntimeError):
    """Base class for polite-fetch failures."""


class FetchError(ScrapeError):
    def __init__(self, url, status=None, message=""):
        self.url = url
        self.status = status
        super().__init__(
            message
            or (
                "HTTP %s for %s" % (status, url)
                if status
                else "request failed for %s" % url
            )
        )


class RobotsDisallowed(ScrapeError):
    def __init__(self, url, reason=""):
        self.url = url
        super().__init__(
            "robots.txt disallows %s%s" % (url, " (%s)" % reason if reason else "")
        )


def parse_retry_after(value):
    """Seconds to wait from a Retry-After header (delta-seconds or HTTP-date)."""
    if not value:
        return None
    value = value.strip()
    try:
        seconds = float(value)
    except ValueError:
        try:
            when = email.utils.parsedate_to_datetime(value)
        except (TypeError, ValueError, OverflowError):
            return None
        if when.tzinfo is None:
            when = when.replace(tzinfo=timezone.utc)
        seconds = (when - datetime.now(timezone.utc)).total_seconds()
    if seconds <= 0:
        return 0.0
    return min(seconds, MAX_RETRY_AFTER)


class RobotsPolicy:
    def __init__(self, parser=None, deny_all=False, reason="", crawl_delay=0.0):
        self.parser = parser
        self.deny_all = deny_all
        self.reason = reason
        self.crawl_delay = max(0.0, float(crawl_delay or 0.0))

    def allows(self, url):
        if self.deny_all:
            return False
        if self.parser is None:
            return True
        return self.parser.can_fetch(USER_AGENT, url)


class RobotsCache:
    """Fetch and cache robots.txt per origin; fail closed when unavailable."""

    def __init__(self, user_agent=USER_AGENT):
        self.user_agent = user_agent
        self._cache = {}

    @staticmethod
    def origin_of(url):
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            return None
        return "%s://%s" % (parsed.scheme, parsed.netloc)

    def policy_for(self, url):
        origin = self.origin_of(url)
        if not origin:
            return RobotsPolicy()
        if origin in self._cache:
            return self._cache[origin]
        policy = self._load(origin)
        self._cache[origin] = policy
        return policy

    def _load(self, origin):
        robots_url = origin + "/robots.txt"
        req = urllib.request.Request(
            robots_url,
            headers={"User-Agent": self.user_agent, "Accept": "text/plain,*/*"},
        )
        try:
            with urllib.request.urlopen(req, timeout=ROBOTS_TIMEOUT) as response:
                if urlparse(response.geturl()).scheme.lower() != "https":
                    return RobotsPolicy(
                        deny_all=True, reason="robots.txt redirected away from HTTPS"
                    )
                body = response.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as err:
            if err.code in (404, 410):
                parser = RobotFileParser()
                parser.parse([])
                return RobotsPolicy(parser=parser)
            return RobotsPolicy(
                deny_all=True, reason="HTTP %s fetching robots.txt" % err.code
            )
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as err:
            reason = getattr(err, "reason", err)
            return RobotsPolicy(deny_all=True, reason="robots.txt unreachable: %s" % reason)

        parser = RobotFileParser()
        parser.parse(body.splitlines())
        delay = parser.crawl_delay(self.user_agent)
        if delay is None:
            delay = parser.crawl_delay(BOT_TOKEN)
        return RobotsPolicy(parser=parser, crawl_delay=delay or 0.0)


class Throttle:
    """Minimum spacing between requests to the same origin."""

    def __init__(self, delay=0.5, sleep=time.sleep, clock=time.monotonic):
        self.delay = max(0.0, float(delay))
        self._sleep = sleep
        self._clock = clock
        self._last = {}

    def wait(self, url, extra_delay=0.0):
        origin = RobotsCache.origin_of(url) or url
        interval = max(self.delay, float(extra_delay or 0.0))
        now = self._clock()
        last = self._last.get(origin)
        if last is not None and interval > 0:
            remaining = interval - (now - last)
            if remaining > 0:
                self._sleep(remaining)
        self._last[origin] = self._clock()


class PoliteFetcher:
    def __init__(
        self,
        delay=0.5,
        user_agent=USER_AGENT,
        max_retries=DEFAULT_MAX_RETRIES,
        timeout=DEFAULT_TIMEOUT,
        sleep=time.sleep,
        throttle=None,
        robots=None,
    ):
        self.user_agent = user_agent
        self.max_retries = max(0, int(max_retries))
        self.timeout = timeout
        self.sleep = sleep
        self.robots = robots or RobotsCache(user_agent)
        self.throttle = throttle or Throttle(delay, sleep=sleep)

    def _prepare(self, url):
        if urlparse(url).scheme.lower() != "https":
            raise FetchError(url, None, "refusing non-HTTPS URL: %s" % url)
        policy = self.robots.policy_for(url)
        if not policy.allows(url):
            raise RobotsDisallowed(url, policy.reason or "blocked by robots.txt")
        return policy

    def _retry_sleep(self, attempt, retry_after=None):
        wait = retry_after if retry_after is not None else BACKOFF_BASE * (2**attempt)
        wait = max(0.0, min(float(wait), MAX_RETRY_AFTER))
        if wait > 0:
            self.sleep(wait)

    def fetch_text(self, url, accept="text/html,*/*", timeout=None):
        """Fetch a URL with robots/throttle/backoff. Returns (text, status)."""
        policy = self._prepare(url)
        timeout = timeout or self.timeout
        for attempt in range(self.max_retries + 1):
            self.throttle.wait(url, policy.crawl_delay)
            req = urllib.request.Request(
                url,
                headers={"User-Agent": self.user_agent, "Accept": accept},
            )
            try:
                with urllib.request.urlopen(req, timeout=timeout) as response:
                    if urlparse(response.geturl()).scheme.lower() != "https":
                        raise FetchError(
                            url,
                            None,
                            "redirected away from HTTPS: %s" % response.geturl(),
                        )
                    body = response.read().decode("utf-8", "replace")
                    return body, response.status
            except urllib.error.HTTPError as err:
                if err.code in RETRY_STATUSES and attempt < self.max_retries:
                    retry_after = parse_retry_after(err.headers.get("Retry-After"))
                    self._retry_sleep(attempt, retry_after)
                    continue
                raise FetchError(
                    url, err.code, "HTTP %s for %s" % (err.code, url)
                ) from None
            except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as err:
                if attempt < self.max_retries:
                    self._retry_sleep(attempt)
                    continue
                reason = getattr(err, "reason", err)
                raise FetchError(
                    url, None, "request failed for %s: %s" % (url, reason)
                ) from None
        raise FetchError(url, None, "gave up after %s attempts for %s" % (self.max_retries + 1, url))

    def fetch_curl(self, url, timeout=None):
        """Fetch via curl with --fail/--retry, robots check and shared throttle."""
        policy = self._prepare(url)
        timeout = timeout or self.timeout
        self.throttle.wait(url, policy.crawl_delay)
        cmd = [
            "curl",
            "-fsSL",
            "--proto",
            "=https",
            "--proto-redir",
            "=https",
            "--http1.1",
            "--retry",
            "3",
            "--retry-all-errors",
            "--retry-delay",
            "2",
            "--connect-timeout",
            "20",
            "--max-time",
            str(int(timeout)),
            "-A",
            self.user_agent,
            url,
        ]
        try:
            result = subprocess.run(
                cmd, capture_output=True, text=True, timeout=timeout + 15
            )
        except (OSError, subprocess.SubprocessError) as err:
            raise FetchError(url, None, "curl failed for %s: %s" % (url, err)) from None
        if result.returncode != 0:
            lines = (result.stderr or "").strip().splitlines()
            detail = ": %s" % lines[-1] if lines else ""
            raise FetchError(
                url,
                None,
                "curl exited %s for %s%s" % (result.returncode, url, detail),
            )
        return result.stdout, 200
