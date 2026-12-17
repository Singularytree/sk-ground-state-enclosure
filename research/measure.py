"""Log resource use for a single command and its output on Linux."""
from pathlib import Path
import sys, subprocess, time, resource, platform
cpu=next(line.split(':')[1].strip() for line in Path('/proc/cpuinfo').read_text().splitlines() if line.startswith("model name"))
print(cpu,platform.system(),platform.machine(),platform.python_version(),flush=True)
print('command',*sys.argv[1:],flush=True)
t=time.perf_counter()
p=subprocess.run(sys.argv[1:])
r=resource.getrusage(resource.RUSAGE_CHILDREN)
print(f'wall {time.perf_counter()-t:.4f} s | user {r.ru_utime:.4f} s | system {r.ru_stime:.4f} s | max RSS {r.ru_maxrss} KiB | exit {p.returncode}')
sys.exit(p.returncode)
