"""Turn raw/tree.nex + raw/crosswalk.csv into site/data/birds.js (run once)."""
import csv, json, re
from pathlib import Path

root = Path(__file__).parent
text = (root / "raw/tree.nex").read_text(encoding="utf-8")
newick = next(l for l in text.splitlines() if l.lstrip().startswith("TREE ")).split("[&R]")[1]
newick = re.sub(r"\[[^\]]*\]", "", newick).strip()

# Parse into flat arrays; a parent always comes before its children.
parent, length, label = [-1], [0.0], [""]
node = 0
for tok in re.findall(r"[(),;]|:[^(),;:]+|[^(),;:]+", newick):
    if tok == "(" or tok == ",":
        up = node if tok == "(" else parent[node]
        parent.append(up); length.append(0.0); label.append("")
        node = len(parent) - 1
    elif tok == ")":
        node = parent[node]
    elif tok[0] == ":":
        length[node] = float(tok[1:])
    elif tok != ";":
        label[node] = tok

has_child = set(parent)
tips = {label[i].replace("_", " "): i for i in range(len(parent)) if i not in has_child}

species, missing = [], []
# Picture path and life-history facts, from the Birding Wrapped data (AviList names).
extra = json.loads((root.parent / "BirdWrapped/site/data/birds.json").read_text(encoding="utf-8"))["rows"]
by_sci, by_name = {r[0]: r for r in extra}, {r[1].lower(): r for r in extra}
with open(root / "raw/crosswalk.csv", encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        if r["CATEGORY"] != "species":
            continue
        for name in (r["SCI_NAME"], r["sci_name_2025"], r["ott_name"]):
            if name in tips:
                x = by_sci.get(r["SCI_NAME"]) or by_name.get(r["PRIMARY_COM_NAME"].lower())
                species.append([tips[name], r["SCI_NAME"], r["PRIMARY_COM_NAME"], r["ORDER"], r["FAMILY"], *(x[5:10] if x else [])])
                break
        else:
            missing.append(r["SCI_NAME"])

data = {"parent": parent, "length": [round(x, 4) for x in length], "species": species}
out = root / "site/data/birds.js"
out.write_text("window.BIRDS=" + json.dumps(data, separators=(",", ":")) + ";", encoding="utf-8")
print("nodes", len(parent), "tips", len(tips), "matched", len(species), "missing", len(missing), missing[:10])
print("KB", out.stat().st_size // 1024)
