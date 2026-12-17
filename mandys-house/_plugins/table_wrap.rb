# Wraps every converted Markdown table in a scroll container, so a wide table
# scrolls sideways instead of stretching the page. The container is focusable
# (arrow keys scroll it) and named (screen readers know what they landed on).
#
# Header cells also get an explicit `scope`: `scope="col"` inside <thead> and
# `scope="row"` for any <th> a table uses as a row header. Browsers infer both
# from the markup, but screen readers announce the association only reliably
# when it is written down (WCAG 1.3.1). Markdown tables only produce column
# headers, so a table that needs row headers has to be hand-written HTML —
# which this pass also covers.
#
# The hook runs after Markdown conversion, so escaped `<table>` text inside a
# code block is not touched.
module MandysHouse
  module TableWrap
    TABLE = %r{<table\b.*?</table>}m
    HEADER_ROW = %r{<thead\b.*?</thead>}m
    FIRST_HEADER = %r{<th\b[^>]*>(.*?)</th>}m
    TH_CELL = %r{<th\b[^>]*>}

    def self.columns(table)
      table[HEADER_ROW].to_s.scan(/<th\b/).length
    end

    def self.label_for(table, index)
      text = table[FIRST_HEADER, 1].to_s.gsub(/<[^>]+>/, " ").gsub(/\s+/, " ").strip
      text = text.gsub('"', "&quot;")
      return "Table #{index}" if text.length < 3 || text == "#"

      "Table #{index}: #{text}"
    end

    # Adds `scope` to a header cell unless a scope is already there.
    def self.with_scope(cell, scope)
      return cell if cell =~ /\bscope\s*=/

      cell.sub(/\A<th\b/, %(<th scope="#{scope}"))
    end

    # Column headers first (inside <thead>), then any row headers left over.
    def self.add_scopes(table)
      out = table.gsub(HEADER_ROW) do |head|
        head.gsub(TH_CELL) { |cell| with_scope(cell, "col") }
      end
      out.gsub(TH_CELL) { |cell| with_scope(cell, "row") }
    end

    def self.wrap(content)
      index = 0
      content.gsub(TABLE) do |table|
        index += 1
        label = label_for(table, index)
        cols = columns(table)
        %(<div class="table-wrap" data-cols="#{cols}" role="region" aria-label="#{label}" tabindex="0">#{add_scopes(table)}</div>)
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
