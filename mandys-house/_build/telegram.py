#!/usr/bin/env python3
"""Post new journal articles to the Telegram channel.

Runs from .github/workflows/telegram.yml after the daily site rebuild, and by
hand from the Actions tab. Reads the site's Atom feed, posts anything that has
not been posted before, and remembers what it sent so a rerun is harmless.

Standard library only: no pip step in CI, nothing to keep patched.

Environment
  TELEGRAM_BOT_TOKEN  BotFather token (repository secret)
  TELEGRAM_CHAT_ID    channel id, usually -100… (repository secret)
  TELEGRAM_EXTRA_BUTTON_URL   optional second button URL; empty by default
                      (no second button), set a URL to show one
  TELEGRAM_EXTRA_BUTTON_TEXT  optional second button label; default
                      "Join the group discussion" when a URL is set
  FEED_URL            default https://mandys.house/feed.xml
  STATE_FILE          default telegram-seen.json, restored from the
                      telegram-state branch and saved back after each run
  DRY_RUN             "true": print the message, send nothing
  FORCE_LATEST        "true": post the newest article even if already sent

The feed is sorted oldest to newest. On a normal run only the newest unseen
article is posted; older unseen entries are recorded as seen so a missed day
does not turn into a backlog of posts.
"""
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ATOM = "{http://www.w3.org/2005/Atom}"

FEED_URL = os.environ.get("FEED_URL", "https://mandys.house/feed.xml")
TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
# Kept for older workflow copies; the generic names below take precedence.
GROUP_URL = os.environ.get("TELEGRAM_GROUP_URL", "").strip()
EXTRA_URL = os.environ.get("TELEGRAM_EXTRA_BUTTON_URL", GROUP_URL).strip()
EXTRA_TEXT = (
    os.environ.get("TELEGRAM_EXTRA_BUTTON_TEXT", "Join the group discussion").strip()
    or "Join the group discussion"
)
STATE = Path(os.environ.get("STATE_FILE", "telegram-seen.json"))
DRY_RUN = os.environ.get("DRY_RUN", "").lower() in ("1", "true", "yes")
FORCE_LATEST = os.environ.get("FORCE_LATEST", "").lower() in ("1", "true", "yes")

# Telegram rejects messages over 4096 characters. The feed summary is the
# article's meta description, so this never bites — but a longer feed would.
MAX_TEXT = 3800
MAX_ATTEMPTS = 3
MAX_BACKOFF = 30


def redact(value):
    """Strip bot tokens and Telegram bot URLs from anything we might print."""
    text = str(value)
    if TOKEN:
        text = text.replace(TOKEN, "[redacted]")
    text = re.sub(
        r"(https?://api\.telegram\.org/bot)[^/\s\"']+",
        r"\1[redacted]",
        text,
    )
    return text


def retry_delay(attempt):
    return min(2 ** (attempt + 1), MAX_BACKOFF)


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "mandys-house-bot"})
    with urllib.request.urlopen(req, timeout=30) as response:
        return response.read()


def read_feed(data):
    """Entries from the Atom feed, as dicts."""
    root = ET.fromstring(data)
    entries = []
    for node in root.findall(ATOM + "entry"):
        link = ""
        for candidate in node.findall(ATOM + "link"):
            if candidate.get("rel") in (None, "alternate") and candidate.get("href"):
                link = candidate.get("href")
                break
        entries.append(
            {
                "id": (node.findtext(ATOM + "id") or link).strip(),
                "title": (node.findtext(ATOM + "title") or "").strip(),
                "link": link.strip(),
                "summary": (node.findtext(ATOM + "summary") or "").strip(),
                "published": (node.findtext(ATOM + "published") or "").strip(),
            }
        )
    return entries


def load_seen():
    if not STATE.exists():
        return set()
    try:
        return set(json.loads(STATE.read_text(encoding="utf-8")))
    except (ValueError, OSError):
        # A corrupt state file must not stop the post; worst case the
        # bootstrap below replays it.
        print("state file unreadable, starting fresh")
        return set()


def save_seen(seen):
    STATE.write_text(json.dumps(sorted(seen), indent=2) + "\n", encoding="utf-8")


def message_text(entry):
    """Telegram HTML. Everything from the feed is escaped, then the markup is
    added around it, so a title containing < or & cannot break the message."""
    title = html.escape(entry["title"], quote=False)
    summary = html.escape(entry["summary"], quote=False)
    if entry["link"]:
        head = '<b><a href="%s">%s</a></b>' % (
            html.escape(entry["link"], quote=True),
            title,
        )
    else:
        head = "<b>%s</b>" % title
    if not summary:
        return head
    text = head + "\n\n" + summary
    # Never slice the composed markup: a cut inside an entity or a tag would
    # make Telegram reject the message. Drop the summary instead.
    if len(text) > MAX_TEXT:
        return head
    return text


def reply_markup(link):
    """Buttons under an announcement: the article and an optional extra link."""
    rows = []
    if link:
        rows.append([{"text": "Read the article", "url": link}])
    if EXTRA_URL:
        rows.append([{"text": EXTRA_TEXT, "url": EXTRA_URL}])
    return {"inline_keyboard": rows} if rows else None


def send(text, link):
    payload = {
        "chat_id": CHAT_ID,
        "text": text,
        "parse_mode": "HTML",
        "disable_web_page_preview": True,
    }
    markup = reply_markup(link)
    if markup:
        payload["reply_markup"] = markup

    body = json.dumps(payload).encode("utf-8")
    for attempt in range(MAX_ATTEMPTS):
        req = urllib.request.Request(
            "https://api.telegram.org/bot%s/sendMessage" % TOKEN,
            data=body,
            headers={"Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as response:
                reply = json.load(response)
            break
        except urllib.error.HTTPError as err:
            raw_detail = err.read().decode("utf-8", "replace")
            detail = redact(raw_detail)
            if err.code == 429 and attempt < MAX_ATTEMPTS - 1:
                wait = 5
                try:
                    wait = int(json.loads(raw_detail)["parameters"]["retry_after"])
                except (ValueError, KeyError, TypeError):
                    pass
                wait = max(1, min(wait, 60))
                print("rate limited, waiting %ss" % wait)
                time.sleep(wait)
                continue
            if 500 <= err.code < 600 and attempt < MAX_ATTEMPTS - 1:
                wait = retry_delay(attempt)
                print("Telegram server error %s, retrying in %ss" % (err.code, wait))
                time.sleep(wait)
                continue
            raise SystemExit(
                redact("Telegram refused the message (%s): %s" % (err.code, detail))
            )
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as err:
            reason = redact(getattr(err, "reason", err))
            if attempt < MAX_ATTEMPTS - 1:
                wait = retry_delay(attempt)
                print("Telegram request failed (%s), retrying in %ss" % (reason, wait))
                time.sleep(wait)
                continue
            raise SystemExit(
                redact(
                    "Telegram request failed after %d attempts: %s"
                    % (MAX_ATTEMPTS, reason)
                )
            )
        except ValueError as err:
            reason = redact(err)
            if attempt < MAX_ATTEMPTS - 1:
                wait = retry_delay(attempt)
                print("Telegram response unreadable (%s), retrying in %ss" % (reason, wait))
                time.sleep(wait)
                continue
            raise SystemExit(
                redact("Telegram returned an unreadable response: %s" % reason)
            )
    else:
        raise SystemExit("gave up after %d attempts" % MAX_ATTEMPTS)

    if not isinstance(reply, dict) or not reply.get("ok"):
        description = reply.get("description") if isinstance(reply, dict) else reply
        raise SystemExit(redact("Telegram said: %s" % description))
    return reply


def main():
    if not DRY_RUN and (not TOKEN or not CHAT_ID):
        raise SystemExit(
            "TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID are not set. Add them under "
            "Settings -> Secrets and variables -> Actions."
        )

    entries = read_feed(fetch(FEED_URL))
    if not entries:
        print("feed has no entries; nothing to do")
        return

    # Oldest first, so a backlog lands in the channel in reading order.
    entries.sort(key=lambda e: e["published"])

    seen = load_seen()
    seeded = False
    if not seen:
        # First run, or the cache was evicted. Record everything currently in
        # the feed without posting it: the channel should not receive forty
        # back-articles the day the bot is switched on.
        seen = {e["id"] for e in entries}
        seeded = True
        print("bootstrap: recorded %d existing articles, posting none" % len(seen))

    skipped = []
    if FORCE_LATEST:
        todo = [entries[-1]]
    else:
        unseen = [e for e in entries if e["id"] not in seen]
        if unseen:
            # Only the newest article goes to Telegram. If the site missed a
            # few days, the older unseen entries are marked as seen after the
            # latest one succeeds, rather than being posted as a backlog.
            todo = [unseen[-1]]
            skipped = unseen[:-1]
        else:
            todo = []

    if not todo:
        if seeded:
            save_seen(seen)
        print("nothing new (%d entries in feed, all posted already)" % len(entries))
        return

    if skipped:
        print(
            "skipping %d older unseen article(s); posting only %s"
            % (len(skipped), todo[0]["link"])
        )

    failed = False
    for entry in todo:
        text = message_text(entry)
        if DRY_RUN:
            print("--- would post " + entry["link"])
            print(text)
            if skipped:
                print("--- would mark as seen without posting:")
                for old_entry in skipped:
                    print(old_entry["link"])
            continue
        try:
            send(text, entry["link"])
        except SystemExit as err:
            # Stop at the first failure so the article stays queued for the
            # next run, and so the run goes red and someone looks.
            print(redact("failed: %s — %s" % (entry["title"], err)))
            failed = True
            break
        seen.add(entry["id"])
        for old_entry in skipped:
            seen.add(old_entry["id"])
        save_seen(seen)
        print("posted: %s" % entry["title"])
        if skipped:
            print("marked %d older unseen article(s) as seen" % len(skipped))

    if failed:
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as err:  # never dump a traceback that could include the bot URL
        print("failed: %s" % redact(err), file=sys.stderr)
        sys.exit(1)
