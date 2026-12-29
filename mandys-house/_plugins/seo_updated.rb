# jekyll-seo-tag builds `dateModified` from `last_modified_at`, falling back
# to `date`. Posts record the edit date as `updated`, so copy it across before
# the `{% seo %}` tag renders.
#
# Guides record their last check as `reviewed`, and the byline reads `updated`,
# then `reviewed`, then the publish `date`. Copy that same chain into
# `last_modified_at` for guides so the structured data matches the visible
# review date. Posts and other documents keep the `updated`-only behaviour.
#
# The field stays `updated` in front matter because that is what the authors
# and the migration script write; `last_modified_at` is only fed the value so
# the structured data reports the revision date rather than the publish date.
module MandysHouse
  module UpdatedDates
    def self.apply(doc)
      candidates = [doc.data["updated"]]
      if doc.respond_to?(:collection) && doc.collection && doc.collection.label == "guides"
        candidates << doc.data["reviewed"] << doc.data["date"]
      end
      updated = candidates.find { |value| !value.nil? && !value.to_s.empty? }
      return if updated.nil?
      return if doc.data["last_modified_at"]

      doc.data["last_modified_at"] = updated
    end
  end
end

Jekyll::Hooks.register :documents, :pre_render do |doc|
  MandysHouse::UpdatedDates.apply(doc)
end
