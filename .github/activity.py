import json
import os
import re
from pathlib import Path
from urllib.request import Request, urlopen

card = Path("highlights.svg")
svg = card.read_text(encoding="utf-8")
for key, query in {
    "commits": "commits?q=author:Mr-Spectr",
    "prs": "issues?q=author:Mr-Spectr+is:pr+is:public",
    "issues": "issues?q=author:Mr-Spectr+is:issue+is:public",
}.items():
    request = Request(f"https://api.github.com/search/{query}&per_page=1")
    if token := os.getenv("GITHUB_TOKEN"):
        request.add_header("Authorization", f"Bearer {token}")
    with urlopen(request, timeout=30) as response:
        result = json.load(response)
    count = result["total_count"]
    if result["incomplete_results"] or type(count) is not int or count < 0:
        raise ValueError(f"Invalid search result for {key}")
    svg, matches = re.subn(fr'(<text id="{key}"[^>]*>)[0-9,]+</text>',
                           fr'\g<1>{count:,}</text>', svg)
    if matches != 1:
        raise ValueError(f"Expected exactly one {key} counter")
    print(key, count)

# Publish only after all three searches succeeded.
card.write_text(svg, encoding="utf-8")
