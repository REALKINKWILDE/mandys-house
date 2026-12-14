# jekyll-seo-tag builds `dateModified` from `last_modified_at`, falling back
# to `date`. Posts record the edit date as `updated`, so copy it across before
# the `{% seo %}` tag renders.
#
# The field stays `updated` in front matter because that is what the authors
# and the migration script write; `last_modified_at` is only fed the value so
# the structured data reports the revision date rather than the publish date.
module MandysHouse
  module UpdatedDates
    def self.apply(doc)
      updated = doc.data["updated"]
      return if updated.nil? || updated.to_s.empty?
      return if doc.data["last_modified_at"]

      doc.data["last_modified_at"] = updated
    end
  end
end

Jekyll::Hooks.register :documents, :pre_render do |doc|
  MandysHouse::UpdatedDates.apply(doc)
end
