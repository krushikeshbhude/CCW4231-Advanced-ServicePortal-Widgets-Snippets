"""VO script (### sNN · Title blocks, *[graphics notes]* removed) -> blocks.json.  Usage: python blocks.py SCRIPT.md OUT.json"""
import re, json, sys
s = open(sys.argv[1]).read(); out = {}
for m in re.finditer(r'^### (s\d+)[^\n]*\n(.*?)(?=^### |^---)', s, re.S | re.M):
    t = re.sub(r'^\*\[.*?\]\*\s*$', '', m.group(2), flags=re.M | re.S)
    out[m.group(1)] = re.sub(r'\n{2,}', '\n\n', t).strip()
json.dump(out, open(sys.argv[2], 'w'), indent=1)
print(len(out), 'blocks,', len(' '.join(out.values()).split()), 'words')
