import os

def build_ui(report):
    name = report["name"].replace(".","_")
    controls = ""
    for c in report["commands"]:
        controls += f"<button onclick=\"runTool('{c}')\">{c}</button><br>"

    html = f"""
<h2>{report['name']}</h2>
<p>Size: {report['size']}</p>
<p>Hash: {report['hash']}</p>

<h3>Capabilities</h3>
<ul>{"".join(f"<li>{c}</li>" for c in report['caps'])}</ul>

<h3>Controls</h3>
{controls}

<h3>Telemetry</h3>
<pre id="telemetry"></pre>

<script src="/static/tool.js"></script>
"""

    os.makedirs("generated_pages",exist_ok=True)
    open(f"generated_pages/{name}.html","w").write(html)
    return name
