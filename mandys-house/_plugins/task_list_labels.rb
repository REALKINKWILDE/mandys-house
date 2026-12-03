# GFM task lists render a disabled checkbox with no accessible name.
# The list item text is the visual label, so copy it onto the input as
# aria-label. This runs after layout rendering, before Jekyll writes files.
Jekyll::Hooks.register :site, :post_render do |site|
  (site.pages + site.documents).each do |item|
    next unless item.respond_to?(:output) && item.output
    next unless item.output.include?("task-list-item-checkbox")

    item.output = item.output.gsub(
      %r{<li class="task-list-item">\s*(<input[^>]*class="task-list-item-checkbox"[^>]*>)(.*?)</li>}m
    ) do
      input = Regexp.last_match(1)
      body = Regexp.last_match(2)
      text = body.gsub(/<[^>]+>/, " ").gsub(/\s+/, " ").strip
      label = text
              .gsub("&", "&amp;")
              .gsub('"', "&quot;")
              .gsub("<", "&lt;")
              .gsub(">", "&gt;")

      unless input.include?("aria-label")
        input = input.sub(%r{/?>$}) do |closing|
          closing.start_with?("/>") ? %( aria-label="#{label}" />) : %( aria-label="#{label}">)
        end
      end

      %(<li class="task-list-item">#{input}#{body}</li>)
    end

    # Markdown tables only have column headers; make the relationship
    # explicit for assistive technology (WCAG 1.3.1).
    item.output = item.output.gsub(/<th(?![^>]*scope=)(\s|>)/, '<th scope="col"\1')
  end
end
