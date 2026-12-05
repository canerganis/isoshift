"""Post hoc check (6 Dec 2026): are the MDR PBEsol imaginary modes of the O-H references a missing-NAC artefact?

The isotope benchmark loads the MDR phonopy_params files with is_nac=False (src/isoshift_event/benchmark.py).
This script loads the same files with and without the database's own Born charges and dielectric tensor,
for H and D masses, and reports the minimum frequency and the number of modes below -0.05 THz on two
Gamma-centred meshes per entry (the benchmark mesh and about twice its density).
Run from the repo root: .venv/Scripts/python.exe -I scripts/mdr_nac_check.py
Writes results/validation/mdr_nac_check.json.
"""
import json
import lzma
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
MDR = ROOT / "data" / "isoshift" / "dft_phonons" / "mdr_phonondb"
ENTRIES = {"mp-23807": "delta-AlOOH", "mp-23879": "Ca(OH)2", "mp-23891": "NaOH", "mp-643043": "RbOH"}
M_H, M_D = 1.00782503, 2.01410178
THRESH = -0.05  # THz


def load(entry, nac):
    import phonopy
    raw = lzma.open(MDR / entry / "phonopy_params.yaml.xz").read()
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "phonopy_params.yaml"
        f.write_bytes(raw)
        return phonopy.load(str(f), log_level=0, is_nac=nac)


def bench_mesh(entry):
    """The mesh the isotope benchmark used for this entry (results/benchmark/isotope_benchmark.csv)."""
    import csv
    for r in csv.DictReader(open(ROOT / "results" / "benchmark" / "isotope_benchmark.csv")):
        if r["entry"] == entry:
            return [int(x) for x in r["mesh"].split("x")]
    raise KeyError(entry)


def scan(ph, mesh, mass_h):
    masses = [mass_h if s == "H" else m for s, m in zip(ph.primitive.symbols, ph.primitive.masses)]
    ph.masses = masses
    ph.run_mesh(mesh, is_gamma_center=True, with_eigenvectors=False, is_mesh_symmetry=False)
    f = np.asarray(ph.mesh.frequencies)
    # exclude the three acoustic modes at Gamma (index 0 of a Gamma-centred mesh)
    f_all = np.concatenate([f[0, 3:], f[1:].ravel()])
    return {"min_THz": round(float(f.min()), 4), "n_below": int((f_all < THRESH).sum()), "n_modes": int(f_all.size)}


def main():
    out = {"note": "post hoc; MDR PBEsol force constants; acoustic modes at Gamma excluded from n_below",
           "threshold_THz": THRESH, "entries": {}}
    for entry, name in ENTRIES.items():
        rec = {"name": name}
        for nac in (False, True):
            ph = load(entry, nac)
            if nac and ph.nac_params is None:
                rec["nac_available"] = False
                continue
            m1 = bench_mesh(entry)
            m2 = [2 * x for x in m1]
            for mesh in (m1, m2):
                for iso, mh in (("H", M_H), ("D", M_D)):
                    rec[f"nac_{'on' if nac else 'off'}_{'x'.join(map(str, mesh))}_{iso}"] = scan(ph, mesh, mh)
        out["entries"][entry] = rec
        print(entry, name, {k: v for k, v in rec.items() if k.endswith("_H")}, flush=True)
    p = ROOT / "results" / "validation" / "mdr_nac_check.json"
    p.write_text(json.dumps(out, indent=1))
    print("wrote", p)


if __name__ == "__main__":
    sys.exit(main())
