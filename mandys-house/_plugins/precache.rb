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

    def self.collect(destination)
      pages = []
      assets = []

      Dir.glob(File.join(destination, "**", "*")).sort.each do |path|
        next unless File.file?(path)

        relative = path.delete_prefix("#{destination}/").tr(File::SEPARATOR, "/")
        next if SKIP_FILES.include?(relative)
        next if SKIP_PREFIXES.any? { |prefix| relative.start_with?(prefix) }

        if relative.end_with?(".html")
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
