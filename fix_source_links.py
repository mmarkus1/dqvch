"""
Post-process Widoco HTML output: replace internal anchor hrefs on external source
URIs with direct external links, so wasDerivedFrom/hadPrimarySource/wasInfluencedBy
entries link out to the actual DOI/URL instead of a broken page-internal anchor.

Widoco renders external-resource links as:
  <a href="#d4e1032" title="https://doi.org/...">Label</a>
This script rewrites them to:
  <a href="https://doi.org/..." target="_blank" title="https://doi.org/...">Label</a>
"""

import re
import sys
from pathlib import Path

PATTERN = re.compile(
    r'(<a\s[^>]*?)href="(#[^"]+)"([^>]*?title="(https?://[^"]+)"[^>]*?>)',
    re.DOTALL,
)


def fix_file(path: Path) -> bool:
    text = path.read_text(encoding="utf-8")

    def replace(m: re.Match) -> str:
        url = m.group(4)
        # Rebuild the tag: swap href to the real URL, keep title, add target=_blank
        prefix = m.group(1)
        suffix = m.group(3)
        tag = f'{prefix}href="{url}" target="_blank"{suffix}'
        # Avoid duplicating target="_blank" if already present
        tag = re.sub(r'(\s*target="_blank")+', ' target="_blank"', tag)
        return tag

    new_text, count = PATTERN.subn(replace, text)
    if count:
        path.write_text(new_text, encoding="utf-8")
    return count > 0


def main(out_dir: str) -> None:
    root = Path(out_dir)
    html_files = list(root.rglob("*.html"))
    changed = 0
    for f in html_files:
        if fix_file(f):
            changed += 1
            print(f"  fixed: {f.relative_to(root)}")
    print(f"Done. {changed}/{len(html_files)} files updated.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python fix_source_links.py <widoco-out-dir>")
        sys.exit(1)
    main(sys.argv[1])
