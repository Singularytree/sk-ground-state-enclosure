# Reproduce the enclosure

Start in a fresh copy of the complete repository or extracted research ZIP. The primary calculation uses only Python 3.12 and its standard library. The verifier runs offline on a CPU. It reads the witnesses, computes bounds and regenerates the Lean data modules. It does not need the experimental search code.

## Windows

Double-click **Verify.cmd** for the primary checks. From PowerShell you can also use the following commands. The first checks integrity alone. The second runs the calculation.

```powershell
.\Verify.cmd --hashes
.\Verify.cmd
```

For the additional arithmetic implementation, install python-flint into a separate environment. Use the same interpreter for installation and verification.

```powershell
py -3.12 -m venv ..\sk-env
..\sk-env\Scripts\python.exe -m pip install python-flint==0.9.0
..\sk-env\Scripts\python.exe -B verify.py --full
```

## Linux and macOS

```sh
python3 -B verify.py --hashes
python3 -B verify.py
python3.12 -m venv ../sk-env
../sk-env/bin/python -m pip install python-flint==0.9.0
../sk-env/bin/python -B verify.py --full
```

The third through fifth lines are optional. Package installation may require network access and a supported wheel. Use the Python 3.12 executable for your platform in the remaining examples. Linux x86-64 was tested. Native Windows and macOS runs remain untested.

## Expected output

Look for `PASS all controls`, `PASS both complete generated Lean sources equal archived bytes`, the interval below, and `PASS primary replay` or `PASS primary and independent replays`. Without `--lean`, no Lean compiler runs. Hash checks compare files to this distribution. They cannot establish the validity of the mathematics.

```json
{"interval": ["76316659/100000000", "38158337/50000000"]}
```

The [numerical summary](RESULT.md) lists the expected rounded bounds. The two computations use different approximations and may return different fractions. Each has to prove the same strict inequalities.

## What to inspect

| Files under `research/` | Role |
|---|---|
| `net.txt`, `a64.txt` | Lower controls and upper trial |
| `lower.py`, `upper.py`, `run.py` | Primary checks |
| `audit_lower.py`, `audit_upper.py`, `audit.py` | Alternative arithmetic |
| `tests.py`, `controls.py` | Positive controls, malformed inputs and inadequate witnesses |
| `check_binding.py`, `formal/` | Generated data, equalities and conditional Lean theorem |
| `mutations.py`, `trace_attacks.py` | Deliberate alterations in temporary copies |
| `recheck_trace.py`, `logs/trace.json` | Check the stored arithmetic trace separately |
| `measure.py` | Linux run timing and peak memory |

Run `python -B research/mutations.py` to test the changed numerators and a valid but insufficient trial. Expect both comment attacks and the weaker trial to be rejected. The Lean tests below also require failures in specific declarations. Compiler errors in the negative-test logs are intentional. The successful compiler transcript is [lean.txt](research/logs/lean.txt).

## Recorded runs

The [combined replay](research/logs/replay.txt) ran `python -B -u verify.py --full --lean` in 401.0813 seconds with 3,008,884 KiB peak RSS as measured by the Linux wrapper. Its 38-file manifest covered the computation before typesetting and final documentation. The release manifest also includes the paper, documentation and later logs. The calculations and Lean sources are unchanged. The Lake package version follows the public release number.

The components below ran individually, with other jobs active, on a Xeon Platinum 8370C with Linux x86-64, Python 3.12.16 and python-flint 0.9.0 where used. The Windows launcher was inspected only. See [logs](research/logs) for the complete fractions, versions, commands, memory and elapsed times.

| Command from research/ | Wall seconds | Peak RSS in KiB |
|---|---:|---:|
| python -B -u tests.py --full | 215.2384 | 37,876 |
| python -B -u run.py | 255.5024 | 35,300 |
| python -B -u audit.py | 83.4251 | 29,676 |
| python -B -u recheck_trace.py | 107.6224 | 3,005,844 |
| python -B -u mutations.py --lean | 205.2909 | 1,934,832 |

The numerical run regenerates all trace values. The saved trace is a JSON array containing the 360 row numerators, a singleton list with the upper node at scale 10^30, and the two reduced fractions as strings. It is included so the formal checks can run independently. The deliberate Lean failures appear in separate logs.

## Lean and typesetting

Lean 4.24.0 and precompiled Mathlib v4.24.0 were used. With Lean on PATH and LEAN_PATH pointing at the compiled Mathlib and dependency libraries, run these commands from the repository root. The first is a short check from the stored trace. The second runs the fresh numerical verification and compiles regenerated data. The last two run the fault injections.

    python -B research/recheck_trace.py
    python -B verify.py --full --lean
    python -B research/mutations.py --lean
    python -B research/trace_attacks.py

To skip only the weakened trial use `python -B research/mutations.py --lean --literals-only`. Preserve LF line endings inside the archive. The verification scripts copy sources into a temporary directory, generate fresh data and recompile them with no project-local precompiled modules. On Windows, point PATH at the installed pinned toolchain or set `ELAN_TOOLCHAIN` to `leanprover/lean4:v4.24.0` if your temporary directory has no default toolchain.

An alternative is to enter `research/formal/` and use the pinned Lake project. With a configured local cache run `lake env python -B ../recheck_trace.py` or `lake env python -B ../../verify.py --full --lean`. If dependencies are missing, `lake update` and `lake exe cache get` fetch public dependencies separately. The recorded build used the direct LEAN_PATH route. The Lake bootstrap was not tested. See [FORMAL.md](research/FORMAL.md) for the scope of the resulting conditional theorem.

The primary calculation trusts the Python interpreter, arbitrary-size arithmetic, file parsing, standard library and hardware. Decimal only proposes logarithms that the code verifies by a directed exponential inequality. The second computation also relies on FLINT, Arb and the Python binding. Both use the same witnesses and analytic estimates. Lean checks selected statements under explicit assumptions and uses the Lean kernel and imported Mathlib development.

To rebuild the paper in a disposable copy with a standard TeX Live distribution, copy SK-Ground-State-Enclosure.tex to match.tex in the same folder and run the following. The optional final comparison uses PyMuPDF 1.26.6. Different fonts or TeX versions may change rendering.

    pdflatex -halt-on-error -interaction=nonstopmode match.tex
    pdflatex -halt-on-error -interaction=nonstopmode match.tex
    python -B check_pdf.py match.pdf

## Discovery code

Only for experimental regeneration, copy `research/discover.py` and `research/propose.py` to an empty directory. With NumPy 2.3.5 and SciPy 1.17.0 set `OPENBLAS_NUM_THREADS` to 1, run `python discover.py 64` and then `python propose.py 360 360`. The programs overwrite the witness names in their working directory. Floating-point discovery may vary by platform and plays no role in verification.
