import re
import sys

if len(sys.argv) < 2:
    print("Usage: python HtmlParser.py <input_file>")
    sys.exit(1)

input_file = sys.argv[1]

with open(input_file, "r", encoding="utf-8", errors="ignore") as f:
    data = f.read()

print("// Auto-generated pragma list\n")

# direct tbody-less parser
pattern = re.compile(
    r"<tr><td[^>]*>(?P<func>[^<]+)"
    r"<td[^>]*>[^<]*"
    r"<td[^>]*>[^<]*"
    r"<td[^>]*>(?P<ordinal>\d+)"
    r"[^<]*"
    r"<td[^>]*>(?P<dll>[A-Za-z0-9_\-]+\.dll)",
    re.IGNORECASE
)

for m in pattern.finditer(data):
    func = m.group("func").strip()
    ordinal = m.group("ordinal").strip()
    dll = m.group("dll").strip()
    print(f'#pragma comment(linker, "/export:{func}={dll}.{func},@{ordinal}")')
