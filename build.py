import re
import json

def compile_interaction(input_file):
    print(f"Reading {input_file}...")
    with open(input_file, 'r') as f:
        content = f.read()

    # 1. Extract Definitions
    definitions = {}
    def_pattern = re.compile(r'^\[(.*?)]: (.*)$', re.MULTILINE)
    for match in def_pattern.finditer(content):
        definitions[match.group(1).strip()] = match.group(2).strip()
    
    # Remove definitions from source text
    content = def_pattern.sub('', content).strip()

    # 2. Template for the Widget
    widget_template = """
<div class="skupper-widget" style="font-family: sans-serif; border-left: 4px solid #005fcc; padding: 20px; background: #fff; margin: 20px 0; border-radius: 4px; box-shadow: 0 2px 5px rgba(0,0,0,0.05);">
    <div style="font-size: 1.1rem; line-height: 1.6; color: #333;">
        {paragraph_html}
    </div>
    <div class="def-box" style="margin-top: 15px; padding: 12px; background: #f4f7fa; color: #555; font-style: italic; border-radius: 4px; font-size: 0.95rem; min-height: 40px; display:flex; align-items:center;">
        </div>
    <script>
        (function() {{
            var currentScript = document.currentScript;
            var widget = currentScript.parentElement;
            var select = widget.querySelector('select');
            var display = widget.querySelector('.def-box');
            var defs = {js_defs};
            function update() {{
                display.style.opacity = '0.5';
                setTimeout(function() {{
                    display.innerText = defs[select.value] || "";
                    display.style.opacity = '1';
                }}, 150);
            }}
            select.addEventListener('change', update);
            update();
        }})();
    </script>
</div>
"""

    blocks = content.split('\n\n')
    
    # Lists to hold content for the two different output files
    md_output_blocks = []
    html_output_blocks = []

    for block in blocks:
        # CHECK: Is this an interactive block?
        if '{' in block and '}' in block and '|' in block:
            
            # Helper to create <select> tags
            def make_select(match):
                options = match.group(1).split('|')
                style = "border:none; border-bottom: 2px dashed #005fcc; color: #005fcc; font-weight: bold; font-size: inherit; cursor: pointer; background: transparent; padding: 0 2px;"
                opts_html = "".join([f'<option value="{o}">{o}</option>' for o in options])
                return f'<select style="{style}">{opts_html}</select>'

            html_p = re.sub(r'\{(.*?)\}', make_select, block).replace('\n', ' ')
            
            widget_code = widget_template.format(
                paragraph_html=html_p,
                js_defs=json.dumps(definitions)
            )
            
            # Both MD and HTML files get the widget code
            md_output_blocks.append(widget_code)
            html_output_blocks.append(widget_code)

        # CHECK: Standard Markdown block?
        else:
            # For .md file: keep as is
            md_output_blocks.append(block)

            # For .html file: Simple conversion of Headers and Paragraphs
            if block.startswith('# '):
                html_output_blocks.append(f"<h1 style='font-family:sans-serif; border-bottom:1px solid #eee; padding-bottom:10px;'>{block[2:]}</h1>")
            elif block.startswith('## '):
                html_output_blocks.append(f"<h2 style='font-family:sans-serif;'>{block[3:]}</h2>")
            else:
                html_output_blocks.append(f"<p style='font-family:sans-serif; line-height:1.6; color:#444;'>{block}</p>")

    # 3. Write Output: Markdown File
    with open('output.md', 'w') as f:
        f.write("\n\n".join(md_output_blocks))
    print("Generated output.md")

    # 4. Write Output: HTML File (Wrapped in standard boilerplate)
    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Skupper Interactive</title>
    <style>body {{ max-width: 700px; margin: 40px auto; padding: 20px; background: #f9f9fb; }}</style>
</head>
<body>
    {"".join(html_output_blocks)}
</body>
</html>"""
    
    with open('output.html', 'w') as f:
        f.write(full_html)
    print("Generated output.html")

if __name__ == "__main__":
    compile_interaction('source.md')