# Stamps each build with a version string the service worker can use as a cache
# name, and that the registration URL carries so browsers install the new worker.
#
# Order of preference:
#   1. SW_VERSION from the environment (the deploy workflow passes the commit SHA)
#   2. the short git SHA of the working tree
#   3. the build timestamp
#
# It is exposed as `site.asset_version`, used by _includes/head.html and read by
# assets/js/main.js when it registers the worker.
module MandysHouse
  module AssetVersion
    def self.resolve
      from_env = ENV["SW_VERSION"].to_s.strip
      return from_env unless from_env.empty?

      from_git = begin
        `git rev-parse --short HEAD 2>/dev/null`.strip
      rescue StandardError
        ""
      end
      return from_git unless from_git.empty?

      Time.now.utc.strftime("%Y%m%d%H%M%S")
    end
  end
end

Jekyll::Hooks.register :site, :after_init do |site|
  site.config["asset_version"] = MandysHouse::AssetVersion.resolve
end
