require "json"

# Writes /precache.json after every build — including each rebuild during
# `jekyll serve` — so the service worker can warm the whole site for offline
# reading from a single visit.
#
# It has to run here rather than as a separate step because the list can only be
# known once `_site` exists, and a post-build script leaves `jekyll serve`
# without the file (the worker then asks for a 404 on every page load).
#
# Paths are scope-relative on purpose: no leading slash, so `new URL(path, scope)`
# in the worker keeps a `/repo-name/` base path intact. `index.html` becomes the
# directory URL, because that is what a browser actually requests.
module MandysHouse
  module Precache
    # Splash screens are large and only ever requested by iOS at launch.
    SKIP_PREFIXES = ["assets/splash/"].freeze
    # Never cache the worker itself, or the manifest describing what to cache.
    SKIP_FILES = ["sw.js", "precache.json"].freeze

    # Pages a reader never needs offline, so warming them is pure bandwidth:
    #   * paginated archives (`/news/page/2/`, `/news/category/*/page/2/`) —
    #     the same posts are already in the cache under their own URLs;
    #   * the search page (140 KB of HTML, useless without JS and its index);
    #   * the 404, thank-you and offline shells. `/offline/` is the fallback
    #     the worker itself serves, and `sw.js` has it in its core list;
    #   * the paused content-ideas notice.
    SKIP_PAGE_FILES = ["404.html", "search/index.html", "thanks/index.html",
                       "offline/index.html"].freeze
    SKIP_PAGE_PREFIXES = ["search/", "thanks/", "offline/", "resources/content-ideas/"].freeze
    PAGINATION = %r{(?:\A|/)page/\d+/\z}.freeze

    # Warm only what is useful offline: the guide curriculum, the reference
    # pages and tools, the topic hubs, a little of the site chrome and the
    # newest journal posts. The rest of the journal is cached on first read by
    # the fetch handler, so a single visit no longer pulls every image and
    # article (which used to be ~21 MB decoded).
    NEWEST_POSTS = 20
    KEEP_PAGE_FILES = ["index.html", "guidebook/index.html",
                       "news/index.html", "news/categories/index.html"].freeze
    KEEP_PAGE_PREFIXES = ["guides/", "resources/", "tools/", "topics/",
                          "roundups/", "about/", "accessibility/",
                          "community/", "contact/", "corrections/",
                          "editorial/", "privacy/", "support/", "terms/",
                          "updates/"].freeze

    # Scripts, styles, fonts and the manifest/icons are small and needed by
    # every offline page. Photography is not: the fetch handler caches the
    # image a reader actually sees when that page is opened.
    ASSET_EXTENSIONS = %w[.css .js .woff2 .webmanifest .svg .png .ico].freeze
    ASSET_PREFIXES = ["assets/css/", "assets/js/", "assets/fonts/"].freeze
    ASSET_FILES = %w[
      favicon.ico
      manifest.webmanifest
      assets/img/favicon.svg
      assets/img/favicon-dark.svg
      assets/img/safari-pinned-tab.svg
      assets/icons/apple-touch-icon.png
      assets/icons/icon-192.png
      assets/icons/icon-512.png
      assets/icons/icon-maskable-192.png
      assets/icons/icon-maskable-512.png
      assets/icons/icon-monochrome-512.png
    ].freeze

    def self.url_for(relative)
      return "" if relative == "index.html"
      return relative.delete_suffix("index.html") if relative.end_with?("/index.html")

      relative
    end

    def self.asset?(relative)
      return false unless ASSET_EXTENSIONS.include?(File.extname(relative).downcase)

      ASSET_FILES.include?(relative) ||
        ASSET_PREFIXES.any? { |prefix| relative.start_with?(prefix) }
    end

    def self.skip_page?(relative)
      return true if SKIP_PAGE_FILES.include?(relative)
      return true if SKIP_PAGE_PREFIXES.any? { |prefix| relative.start_with?(prefix) }

      PAGINATION.match?(url_for(relative))
    end

    def self.newest_posts(site)
      return [] unless site && site.posts

      posts = site.posts.respond_to?(:docs) ? site.posts.docs : site.posts
      posts
        .sort_by { |post| post.date || Time.at(0) }
        .reverse
        .first(NEWEST_POSTS)
        .map { |post| post.url.delete_prefix("/") }
    rescue StandardError
      []
    end

    def self.keep_page?(relative, newest_posts)
      url = url_for(relative)
      return true if KEEP_PAGE_FILES.include?(relative)
      return true if KEEP_PAGE_PREFIXES.any? { |prefix| url.start_with?(prefix) }

      newest_posts.include?(url)
    end

    def self.collect(destination, site = nil)
      pages = []
      assets = []
      newest = newest_posts(site)

      Dir.glob(File.join(destination, "**", "*")).sort.each do |path|
        next unless File.file?(path)

        relative = path.delete_prefix("#{destination}/").tr(File::SEPARATOR, "/")
        next if SKIP_FILES.include?(relative)
        next if SKIP_PREFIXES.any? { |prefix| relative.start_with?(prefix) }

        if relative.end_with?(".html")
          next if skip_page?(relative)
          next unless keep_page?(relative, newest)

          pages << url_for(relative)
        elsif asset?(relative)
          assets << relative
        end
      end

      [pages, assets]
    end
  end
end

Jekyll::Hooks.register :site, :post_write do |site|
  pages, assets = MandysHouse::Precache.collect(site.dest, site)

  File.write(
    File.join(site.dest, "precache.json"),
    "#{JSON.generate({ 'pages' => pages, 'assets' => assets })}\n"
  )

  Jekyll.logger.info(
    "Precache:",
    "#{pages.size} pages, #{assets.size} assets for offline"
  )
end
