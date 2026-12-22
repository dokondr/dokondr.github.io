import re
from pathlib import Path

out_dir = Path(".")  # Run inside your exported HTML folder

for html_file in out_dir.glob("*.html"):
    content = html_file.read_text(encoding="utf-8")
    # Fix unescaped quotes inside href="... .html"
    fixed = re.sub(
        r'href="([^"]*?"[^"]*?\.html)"',
        lambda m: 'href="' + m.group(1).replace('"', '%22') + '"',
        content,
    )
    html_file.write_text(fixed, encoding="utf-8")

