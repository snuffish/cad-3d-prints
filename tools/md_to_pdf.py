#!/usr/bin/env python3
"""Convert a project README.md (with local images and tables) into an A4 PDF manual via Chrome headless."""

import argparse
import html
import os
import re
import shutil
import subprocess
import tempfile

CHROME_BIN = next(
    (
        p
        for p in (
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            shutil.which("google-chrome-stable"),
            shutil.which("google-chrome"),
            shutil.which("chromium"),
            shutil.which("chromium-browser"),
        )
        if p and os.path.isfile(p)
    ),
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
)


def inline_fmt(text: str) -> str:
    text = html.escape(text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    return text


def md_to_html(md_path: str) -> str:
    base_dir = os.path.dirname(os.path.abspath(md_path))
    with open(md_path, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()

    body = []
    i = 0
    in_code = False
    in_ul = False
    in_ol = False

    def close_lists():
        nonlocal in_ul, in_ol
        if in_ul:
            body.append("</ul>")
            in_ul = False
        if in_ol:
            body.append("</ol>")
            in_ol = False

    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            close_lists()
            if not in_code:
                in_code = True
                body.append("<pre><code>")
            else:
                in_code = False
                body.append("</code></pre>")
            i += 1
            continue
        if in_code:
            body.append(html.escape(line) + "\n")
            i += 1
            continue

        stripped = line.strip()
        if not stripped:
            close_lists()
            i += 1
            continue

        if stripped == "---":
            close_lists()
            body.append("<hr/>")
            i += 1
            continue

        m_img = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", stripped)
        if m_img:
            close_lists()
            alt, src = m_img.group(1), m_img.group(2)
            abs_src = f"file://{os.path.join(base_dir, src)}"
            if i + 1 < len(lines) and re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", lines[i + 1].strip()):
                m2 = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", lines[i + 1].strip())
                abs_src2 = f"file://{os.path.join(base_dir, m2.group(2))}"
                body.append(
                    f'<div class="img-pair"><img src="{abs_src}" alt="{html.escape(alt)}"/>'
                    f'<img src="{abs_src2}" alt="{html.escape(m2.group(1))}"/></div>'
                )
                i += 2
                continue
            cls = "diagram-tall" if "wiring" in src.lower() else "diagram-wide"
            body.append(f'<div class="img-wrap"><img class="{cls}" src="{abs_src}" alt="{html.escape(alt)}"/></div>')
            i += 1
            continue

        m_h = re.match(r"^(#{1,3})\s+(.*)$", stripped)
        if m_h:
            close_lists()
            lvl = len(m_h.group(1))
            raw_h = m_h.group(2)
            slug = re.sub(r"[^a-z0-9\s-]", "", raw_h.replace("`", "").lower()).strip()
            slug = re.sub(r"\s+", "-", slug)
            body.append(f'<h{lvl} id="{slug}">{inline_fmt(raw_h)}</h{lvl}>')
            i += 1
            continue

        if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:\-|]+\|$", lines[i + 1].strip()):
            close_lists()
            headers = [c.strip() for c in stripped.strip("|").split("|")]
            body.append("<table><thead><tr>" + "".join(f"<th>{inline_fmt(h)}</th>" for h in headers) + "</tr></thead><tbody>")
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                body.append("<tr>" + "".join(f"<td>{inline_fmt(c)}</td>" for c in cells) + "</tr>")
                i += 1
            body.append("</tbody></table>")
            continue

        m_ul = re.match(r"^(\s*)\*\s+(.*)$", line)
        if m_ul:
            if in_ol:
                body.append("</ol>")
                in_ol = False
            if not in_ul:
                body.append("<ul>")
                in_ul = True
            body.append(f"<li>{inline_fmt(m_ul.group(2))}</li>")
            i += 1
            continue

        m_ol = re.match(r"^(\s*)\d+\.\s+(.*)$", line)
        if m_ol:
            if in_ul:
                body.append("</ul>")
                in_ul = False
            if not in_ol:
                body.append("<ol>")
                in_ol = True
            body.append(f"<li>{inline_fmt(m_ol.group(2))}</li>")
            i += 1
            continue

        close_lists()
        body.append(f"<p>{inline_fmt(stripped)}</p>")
        i += 1

    close_lists()

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>3D Print &amp; Assembly Manual</title>
<style>
  @page {{ size: A4; margin: 14mm 15mm; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
    color: #1e232a;
    font-size: 10pt;
    line-height: 1.48;
    max-width: 100%;
  }}
  h1 {{ font-size: 19pt; color: #203044; margin: 0 0 8px 0; border-bottom: 2px solid #c33034; padding-bottom: 5px; }}
  h2 {{ font-size: 13pt; color: #203044; margin: 16px 0 6px 0; page-break-after: avoid; }}
  h3 {{ font-size: 10.5pt; color: #2d425c; margin: 10px 0 4px 0; page-break-after: avoid; }}
  p {{ margin: 5px 0; }}
  ul, ol {{ margin: 5px 0 8px 18px; padding: 0; }}
  li {{ margin: 3px 0; }}
  code {{
    font-family: "SFMono-Regular", Menlo, Consolas, monospace;
    font-size: 8.8pt;
    background: #f1f4f8;
    padding: 1px 4px;
    border-radius: 3px;
    color: #1b2838;
  }}
  pre {{
    background: #f5f7fa;
    border: 1px solid #d7dfe8;
    border-radius: 6px;
    padding: 9px 11px;
    overflow-x: auto;
    page-break-inside: avoid;
  }}
  pre code {{ background: none; padding: 0; font-size: 7.0pt; line-height: 1.38; }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 8px 0 12px 0;
    font-size: 9pt;
  }}
  thead {{ display: table-header-group; }}
  tr {{ page-break-inside: avoid; }}
  th, td {{ border: 1px solid #d2dae2; padding: 5px 7px; text-align: left; vertical-align: top; }}
  th {{ background: #203044; color: #ffffff; font-weight: 600; }}
  tr:nth-child(even) td {{ background: #f8fafc; }}
  hr {{ border: none; border-top: 1px solid #dce2e8; margin: 12px 0; }}
  .img-pair {{
    display: flex;
    align-items: flex-start;
    gap: 10px;
    justify-content: space-between;
    margin: 8px 0 10px 0;
    page-break-inside: avoid;
  }}
  .img-pair img {{ width: 49%; height: auto; border-radius: 6px; border: 1px solid #d2dae2; }}
  .img-wrap {{ text-align: center; margin: 8px 0 10px 0; page-break-inside: avoid; }}
  .diagram-tall {{ max-height: 135mm; width: auto; max-width: 100%; border-radius: 6px; border: 1px solid #d2dae2; }}
  .diagram-wide {{ width: 100%; max-width: 100%; border-radius: 6px; border: 1px solid #d2dae2; }}
  a {{ color: #2266aa; text-decoration: none; }}
</style>
</head>
<body>
{"".join(body)}
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser(description="Render a project README.md to an A4 PDF manual.")
    parser.add_argument("readme", help="Path to README.md")
    parser.add_argument("output", nargs="?", help="Output PDF path (defaults to Manual.pdf next to README.md)")
    args = parser.parse_args()

    md_path = os.path.abspath(args.readme)
    out_pdf = os.path.abspath(args.output or os.path.join(os.path.dirname(md_path), "Manual.pdf"))
    html_doc = md_to_html(md_path)

    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tmp:
        tmp.write(html_doc)
        tmp_path = tmp.name

    try:
        subprocess.run(
            [CHROME_BIN, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={out_pdf}", f"file://{tmp_path}"],
            check=True,
        )
        print(f"Generated {out_pdf}")
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)


if __name__ == "__main__":
    main()
