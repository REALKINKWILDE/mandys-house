# Wraps every converted Markdown table in a scroll container, so a wide table
# scrolls sideways instead of stretching the page. The container is focusable
# (arrow keys scroll it) and named (screen readers know what they landed on).
#
# The hook runs after Markdown conversion, so escaped `<table>` text inside a
# code block is not touched.
module MandysHouse
  module TableWrap
    TABLE = %r{<table\b.*?</table>}m
    HEADER_ROW = %r{<thead\b.*?</thead>}m
    FIRST_HEADER = %r{<th\b[^>]*>(.*?)</th>}m

    def self.columns(table)
      table[HEADER_ROW].to_s.scan(/<th\b/).length
    end

    def self.label_for(table, index)
      text = table[FIRST_HEADER, 1].to_s.gsub(/<[^>]+>/, " ").gsub(/\s+/, " ").strip
      text = text.gsub('"', "&quot;")
      return "Table #{index}" if text.length < 3 || text == "#"

      "Table #{index}: #{text}"
    end

    def self.wrap(content)
      index = 0
      content.gsub(TABLE) do |table|
        index += 1
        %(<div class="table-wrap" data-cols="#{columns(table)}" role="region" aria-label="#{label_for(table, index)}" tabindex="0">#{table}</div>)
      end
    end
  end
end

Jekyll::Hooks.register :pages, :post_convert do |page|
  page.content = MandysHouse::TableWrap.wrap(page.content)
end

Jekyll::Hooks.register :documents, :post_convert do |doc|
  doc.content = MandysHouse::TableWrap.wrap(doc.content)
end
