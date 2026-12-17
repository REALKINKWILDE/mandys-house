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
    #     the worker itself serves, and `sw.js` has it in its core list.
    SKIP_PAGE_FILES = ["404.html", "search/index.html", "thanks/index.html",
                       "offline/index.html"].freeze
    SKIP_PAGE_PREFIXES = ["search/", "thanks/", "offline/"].freeze
    PAGINATION = %r{(?:\A|/)page/\d+/\z}.freeze

    ASSET_EXTENSIONS = %w[.css .js .webmanifest .svg .png .ico .woff2].freeze
    ASSET_PREFIXES = ["assets/images/", "assets/icons/", "assets/img/"].freeze

    def self.url_for(relative)
      return "" if relative == "index.html"
      return relative.delete_suffix("index.html") if relative.end_with?("/index.html")

      relative
    end

    def self.asset?(relative)
      ASSET_EXTENSIONS.include?(File.extname(relative).downcase) ||
        ASSET_PREFIXES.any? { |prefix| relative.start_with?(prefix) }
    end

    def self.skip_page?(relative)
      return true if SKIP_PAGE_FILES.include?(relative)
      return true if SKIP_PAGE_PREFIXES.any? { |prefix| relative.start_with?(prefix) }

      PAGINATION.match?(url_for(relative))
    end

    def self.collect(destination)
      pages = []
      assets = []

      Dir.glob(File.join(destination, "**", "*")).sort.each do |path|
        next unless File.file?(path)

        relative = path.delete_prefix("#{destination}/").tr(File::SEPARATOR, "/")
        next if SKIP_FILES.include?(relative)
        next if SKIP_PREFIXES.any? { |prefix| relative.start_with?(prefix) }

        if relative.end_with?(".html")
          next if skip_page?(relative)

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
  pages, assets = MandysHouse::Precache.collect(site.dest)

  File.write(
    File.join(site.dest, "precache.json"),
    "#{JSON.generate({ 'pages' => pages, 'assets' => assets })}\n"
  )

  Jekyll.logger.info(
    "Precache:",
    "#{pages.size} pages, #{assets.size} assets for offline"
  )
end
