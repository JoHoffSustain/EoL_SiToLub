"""List every parametrised exchange and global parameter in the SiToLub openLCA JSON-LD zip.

Usage:  python scripts/list_formulas.py openlca/SiToLub_parametrised_processes.zip > docs/openlca-formulas.md

ecoinvent amounts are licensed, so the output contains no numbers from the database:
original exchange amounts become `amt`, other numeric constants become `ei_const`,
and the default values of the global parameters are left out.
"""
import json, re, sys, zipfile

NUM = re.compile(r"(?<![A-Za-z_])\d+(?:\.\d+)?(?:[eE][+-]?\d+)?(?![A-Za-z_])")
redact = lambda f: NUM.sub("ei_const", re.sub(r"^[0-9.eE+-]+ \*", "amt *", f))
from collections import defaultdict

zf = zipfile.ZipFile(sys.argv[1])
names = zf.namelist()
load = lambda n: json.loads(zf.read(n))

print("# openLCA parameters and formulas\n")
print("Generated from `openlca/SiToLub_parametrised_processes.zip` by `scripts/list_formulas.py`.\n")
print("`amt` stands for the original ecoinvent 3.12 cut-off amount of the exchange and `ei_const` for another constant taken from ecoinvent. "
      "Neither is published here (ecoinvent licence); both are in the openLCA processes on your own licensed copy.\n")
print("## Global parameters\n\nDefault values are not listed: the benchmark defaults are ecoinvent values.\n\n| Parameter | Type | Formula |\n|---|---|---|")
for n in sorted(x for x in names if x.startswith("parameters/") and x.endswith(".json")):
    p = load(n)
    print(f"| `{p['name']}` | {'dependent' if p.get('formula') else 'input'} | {('`' + redact(p['formula']) + '`') if p.get('formula') else ''} |")

groups = defaultdict(set)
for n in sorted(x for x in names if x.startswith("processes/") and x.endswith(".json")):
    p = load(n)
    proc = p["name"].replace(" | SiToLub parametrised", "")
    loc = (p.get("location") or {}).get("name", "")
    for e in p.get("exchanges", []):
        f = e.get("amountFormula")
        if not f:
            continue
        pattern = redact(f)
        groups[(proc, loc)].add(("input" if e.get("isInput") else "output", e["flow"]["name"], pattern))

print(f"\n## Parametrised processes ({len(groups)})\n")
for (proc, loc), rows in sorted(groups.items()):
    print(f"### {proc} ({loc})\n\n| Direction | Flow | Formula |\n|---|---|---|")
    for d, flow, f in sorted(rows):
        print(f"| {d} | {flow} | `{f}` |")
    print()
