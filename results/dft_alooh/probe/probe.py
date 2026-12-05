"""IsoShift AlOOH DFT timing probe (Kaggle CPU, private).

Measures what the production plan needs, on Kaggle hardware, with PBE and the
production pseudopotentials:
  A. primitive diaspore SCF with 2 vs 4 MPI ranks (pick the faster)
  B. vc-relax of diaspore (mp-625152, 16 atoms) and delta-AlOOH (mp-23807, 8 atoms) at 0 GPa
  C. DFPT timing per irreducible representation at Gamma and at one zone-boundary q, both phases,
     plus the irreducible q and irrep lists for the planned coarse and fine grids (only_init)
  D. one finite-displacement SCF of a 96-atom diaspore supercell (the MLIP screen cell size)
No physics result is scored here. Every step writes report.json so partial runs keep their numbers.
"""
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import time
import urllib.request

T_START = time.time()
BUDGET_S = 10.5 * 3600  # stop launching new steps after this
W = "/kaggle/working"
os.makedirs(W, exist_ok=True)
REPORT = os.path.join(W, "report.json")
report = {"steps": {}}


def save():
    report["elapsed_s"] = round(time.time() - T_START, 1)
    json.dump(report, open(REPORT, "w"), indent=2)


def sh(cmd, timeout):
    t0 = time.time()
    try:
        p = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=timeout)
        rc, out = p.returncode, (p.stdout or "") + (p.stderr or "")
    except subprocess.TimeoutExpired as e:
        rc, out = "timeout", str(e)[-2000:]
    dt = round(time.time() - t0, 1)
    print(f"$ {cmd}\n[exit {rc}, {dt} s]\n{out[-1500:]}\n", flush=True)
    return rc, out, dt


def time_left():
    return BUDGET_S - (time.time() - T_START)


# ---------------------------------------------------------------- setup
_, out, _ = sh("nproc; lscpu | grep -E 'Model name|^CPU\\(s\\)|Thread|Core|Socket'; free -g; df -h /kaggle/working | tail -1", 60)
report["machine"] = out
ENV = "/tmp/qe"
rc, out, dt = sh(
    "cd /tmp && curl -Ls https://micro.mamba.pm/api/micromamba/linux-64/latest | tar -xvj bin/micromamba "
    f"&& /tmp/bin/micromamba create -y -q -p {ENV} -c conda-forge qe=7.6 openmpi", 2400)
report["install"] = {"rc": rc, "s": dt}
os.environ["PATH"] = f"{ENV}/bin:" + os.environ["PATH"]
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OMPI_ALLOW_RUN_AS_ROOT"] = "1"
os.environ["OMPI_ALLOW_RUN_AS_ROOT_CONFIRM"] = "1"
_, out, _ = sh(f"/tmp/bin/micromamba list -p {ENV} | grep -E '^ *(qe|openmpi) '", 60)
report["versions"] = out
save()

PSEUDO = os.path.join(W, "pseudo")
os.makedirs(PSEUDO, exist_ok=True)
UPF = {"H": "H.pbe-kjpaw_psl.1.0.0.UPF", "O": "O.pbe-n-kjpaw_psl.1.0.0.UPF", "Al": "Al.pbe-n-kjpaw_psl.1.0.0.UPF"}
MASS = {"H": 1.00782503, "O": 15.999, "Al": 26.9815385}
report["pseudos"] = {}
for el, fn in UPF.items():
    path = os.path.join(PSEUDO, fn)
    urllib.request.urlretrieve("https://pseudopotentials.quantum-espresso.org/upf_files/" + fn, path)
    report["pseudos"][fn] = hashlib.sha256(open(path, "rb").read()).hexdigest()
save()

# ---------------------------------------------------------------- structures (Materials Project, PBE)
STRUCTS_JSON = r'''__STRUCTS__'''  # filled from data/isoshift/mp_h.json by build.py
S = json.loads(STRUCTS_JSON)
report["structures_sha256"] = hashlib.sha256(STRUCTS_JSON.encode()).hexdigest()

ECUT, ECUTRHO = 60, 480
KSPACING = 0.25  # 1/A, n_i = ceil(|b_i| / s), |b| including 2 pi


def recip_lengths(L):
    import numpy as np
    A = np.array(L, float)
    B = 2 * math.pi * np.linalg.inv(A).T
    return [float(np.linalg.norm(b)) for b in B]


def kgrid(L, s=KSPACING):
    return [max(1, math.ceil(b / s)) for b in recip_lengths(L)]


def pw_input(prefix, calc, L, sites_frac, k, extra_ctrl="", extra_sys="", conv_thr="1e-10", ions_cell=""):
    species = "\n".join(f"{el} {MASS[el]} {UPF[el]}" for el in ("Al", "O", "H"))
    cell = "\n".join(" ".join(f"{x:.10f}" for x in row) for row in L)
    pos = "\n".join(f"{el} {a:.10f} {b:.10f} {c:.10f}" for el, (a, b, c) in sites_frac)
    return f"""&control
  calculation='{calc}', prefix='{prefix}', outdir='{W}/tmp', pseudo_dir='{PSEUDO}',
  tprnfor=.true., tstress=.true., disk_io='low' {extra_ctrl}
/
&system
  ibrav=0, nat={len(sites_frac)}, ntyp=3, ecutwfc={ECUT}, ecutrho={ECUTRHO}, occupations='fixed' {extra_sys}
/
&electrons
  conv_thr={conv_thr}, mixing_beta=0.5
/
{ions_cell}
ATOMIC_SPECIES
{species}
CELL_PARAMETERS angstrom
{cell}
ATOMIC_POSITIONS crystal
{pos}
K_POINTS automatic
{k[0]} {k[1]} {k[2]} 0 0 0
"""


def parse_pw(out_text):
    r = {}
    it = re.findall(r"total cpu time spent up to now is\s+([\d.]+) secs", out_text)
    r["n_scf_iter_total"] = len(it)
    wall = re.findall(r"PWSCF\s*:.*?CPU\s+.*?WALL", out_text)
    r["pwscf_line"] = wall[-1] if wall else None
    e = re.findall(r"!\s+total energy\s+=\s+([-\d.]+) Ry", out_text)
    r["E_Ry"] = float(e[-1]) if e else None
    r["n_k"] = (re.findall(r"number of k points=\s+(\d+)", out_text) or [None])[-1]
    r["ram_est"] = (re.findall(r"Estimated max dynamical RAM per process >\s+([\d.]+ \w+)", out_text) or [None])[-1]
    r["ram_total"] = (re.findall(r"Estimated total dynamical RAM >\s+([\d.]+ \w+)", out_text) or [None])[-1]
    f = re.findall(r"Total force =\s+([\d.]+)", out_text)
    r["total_force_last"] = float(f[-1]) if f else None
    p = re.findall(r"P=\s*([-\d.]+)", out_text)
    r["P_kbar_last"] = float(p[-1]) if p else None
    r["job_done"] = "JOB DONE" in out_text
    r["bfgs_converged"] = "bfgs converged" in out_text
    return r


def last_geometry(out_text, fallback_L, fallback_sites):
    cells = re.findall(r"CELL_PARAMETERS \(angstrom\)\n((?:\s*[-\d.]+\s+[-\d.]+\s+[-\d.]+\n){3})", out_text)
    poss = re.findall(r"ATOMIC_POSITIONS \(crystal\)\n((?:\s*[A-Za-z]+\s+[-\d.]+\s+[-\d.]+\s+[-\d.]+.*\n)+)", out_text)
    if not cells or not poss:
        return fallback_L, fallback_sites, False
    L = [[float(x) for x in ln.split()] for ln in cells[-1].strip().splitlines()]
    sites = []
    for ln in poss[-1].strip().splitlines():
        t = ln.split()
        sites.append((t[0], (float(t[1]), float(t[2]), float(t[3]))))
    return L, sites, True


def run_pw(tag, text, np_, timeout):
    inp, outp = os.path.join(W, f"{tag}.in"), os.path.join(W, f"{tag}.out")
    open(inp, "w").write(text)
    rc, _, dt = sh(f"cd {W} && mpirun --allow-run-as-root --oversubscribe -np {np_} pw.x -nk {min(np_, 2)} -in {inp} > {outp} 2>&1", timeout)
    txt = open(outp).read() if os.path.exists(outp) else ""
    r = parse_pw(txt)
    r.update({"rc": rc, "wall_s": dt, "np": np_})
    if r["n_scf_iter_total"]:
        r["s_per_scf_iter"] = round(dt / r["n_scf_iter_total"], 2)
    report["steps"][tag] = r
    save()
    return r, txt


def sites_of(mp):
    return [(el, tuple(abc)) for el, abc in S[mp]["sites"]]


DIA, DEL = "mp-625152", "mp-23807"

# ---------------------------------------------------------------- A. 2 vs 4 ranks, primitive diaspore SCF
L0, s0 = S[DIA]["lattice"], sites_of(DIA)
k_dia = kgrid(L0)
report["kgrid"] = {DIA: k_dia, DEL: kgrid(S[DEL]["lattice"])}
best_np, best_t = 4, None
for np_ in (2, 4):
    r, _ = run_pw(f"A_dia_scf_np{np_}", pw_input("diaA", "scf", L0, s0, k_dia), np_, 3600)
    if r.get("s_per_scf_iter") and (best_t is None or r["s_per_scf_iter"] < best_t):
        best_np, best_t = np_, r["s_per_scf_iter"]
report["best_np"] = best_np
save()

# ---------------------------------------------------------------- B. vc-relax both phases at 0 GPa
RELAX_CTRL = ", nstep=150, etot_conv_thr=1e-8, forc_conv_thr=7.8e-6"   # 2e-4 eV/A in Ry/bohr
IONS_CELL = "&ions\n  ion_dynamics='bfgs'\n/\n&cell\n  cell_dynamics='bfgs', press=0.0, press_conv_thr=0.2\n/"
relaxed = {}
for mp, tmax in ((DEL, 5400), (DIA, 9000)):
    L, st = S[mp]["lattice"], sites_of(mp)
    r, txt = run_pw(f"B_{mp}_vcrelax", pw_input(f"rx{mp[3:]}", "vc-relax", L, st, kgrid(L), extra_ctrl=RELAX_CTRL, ions_cell=IONS_CELL), best_np, tmax)
    L2, s2, ok = last_geometry(txt, L, st)
    relaxed[mp] = {"lattice": L2, "sites": s2, "from_relax": ok, "converged": r.get("bfgs_converged")}
json.dump(relaxed, open(os.path.join(W, "relaxed_geometries.json"), "w"), indent=1)
report["relaxed_saved"] = True
save()

# ---------------------------------------------------------------- C. DFPT timing
def ph_run(tag, prefix, body, timeout):
    inp, outp = os.path.join(W, f"{tag}.in"), os.path.join(W, f"{tag}.out")
    open(inp, "w").write(body)
    rc, _, dt = sh(f"cd {W} && mpirun --allow-run-as-root --oversubscribe -np {best_np} ph.x -in {inp} > {outp} 2>&1", timeout)
    txt = open(outp).read() if os.path.exists(outp) else ""
    r = {"rc": rc, "wall_s": dt,
         "n_irreps": [int(x) for x in re.findall(r"There are\s+(\d+) irreducible representations", txt)],
         "irr_done": len(re.findall(r"Convergence has been achieved", txt)),
         "n_q": (re.findall(r"Dynamical matrices for .*?\n\s+N\s+xq.*?\n((?:\s+\d+\s+[-\d.]+\s+[-\d.]+\s+[-\d.]+\n)+)", txt, re.S) or [""])[0].count("\n"),
         "job_done": "JOB DONE" in txt,
         "iters_per_irr": [int(x) for x in re.findall(r"iter #\s+(\d+) total cpu time", txt)][-1:] }
    if r["irr_done"]:
        r["s_per_irrep"] = round(dt / r["irr_done"], 1)
    report["steps"][tag] = r
    save()
    return r, txt


GRIDS = {DEL: {"coarse": (2, 2, 2), "fine": (4, 4, 4)}, DIA: {"coarse": (2, 1, 2), "fine": (4, 2, 4)}}  # in MP axis order
for mp in (DEL, DIA):
    if time_left() < 3600:
        break
    g = relaxed[mp]
    pre = f"ph{mp[3:]}"
    run_pw(f"C_{mp}_scf", pw_input(pre, "scf", g["lattice"], g["sites"], kgrid(g["lattice"]), conv_thr="1e-12"), best_np, 3600)
    # q and irrep lists for the planned grids (no response calculation)
    for gname, (n1, n2, n3) in GRIDS[mp].items():
        ph_run(f"C_{mp}_init_{gname}", pre, f"init\n&inputph\n  prefix='{pre}', outdir='{W}/tmp', ldisp=.true., nq1={n1}, nq2={n2}, nq3={n3}, only_init=.true., fildyn='{pre}_{gname}.dyn'\n/\n", 1800)
    # timed irreps: Gamma and a zone-boundary point along the first axis
    for qname, xq in (("G", "0.0 0.0 0.0"), ("X", "0.5 0.0 0.0")):
        if time_left() < 3600:
            break
        ph_run(f"C_{mp}_ph_{qname}", pre,
               f"timing\n&inputph\n  prefix='{pre}', outdir='{W}/tmp', tr2_ph=1e-14, start_irr=1, last_irr=3, fildyn='{pre}_{qname}.dyn'\n/\n{xq}\n", 5400)

# ---------------------------------------------------------------- D. one 96-atom finite-displacement SCF (diaspore 2x1x3 in MP axes = 3x2x1 screen axes)
if time_left() > 3 * 3600:
    import numpy as np
    g = relaxed[DIA]
    rep = (2, 1, 3)
    Ls = [[x * rep[i] for x in g["lattice"][i]] for i in range(3)]
    sites = []
    for i in range(rep[0]):
        for j in range(rep[1]):
            for k in range(rep[2]):
                for el, (a, b, c) in g["sites"]:
                    sites.append((el, ((a + i) / rep[0], (b + j) / rep[1], (c + k) / rep[2])))
    # displace atom 0 by 0.01 A along x (cartesian -> fractional)
    Ainv = np.linalg.inv(np.array(Ls))
    el, f = sites[0]
    cart = np.array(f) @ np.array(Ls) + np.array([0.01, 0, 0])
    sites[0] = (el, tuple(cart @ Ainv))
    run_pw("D_dia_96_fd_scf", pw_input("fd96", "scf", Ls, sites, kgrid(Ls)), best_np, 4 * 3600)

shutil.rmtree(f"{W}/tmp", ignore_errors=True)
report["done"] = True
save()
print("PROBE DONE")
