"""Run pydata.ipynb over and over; if a cell takes too long, record what is stuck."""
import os, sys, time, threading, subprocess, tempfile, shutil, signal, nbformat
from nbclient import NotebookClient
BUDGET, LIMIT, COLD = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3] == "cold"
NB = sys.argv[4]
def sh(c):
    try: return subprocess.run(c, shell=True, capture_output=True, text=True, timeout=40).stdout[-12000:]
    except Exception as e: return repr(e)
def dump(pid, stack):
    print("STUCK kernel pid", pid, flush=True); print(sh("ps -axo pid,ppid,etime,stat,command | grep -vE 'grep|ps -axo' | grep -E 'python|profiler|fc-list|" + str(pid) + "'"))
    try: os.kill(pid, signal.SIGUSR1); time.sleep(2)
    except OSError as e: print(e)
    print("PYTHON STACKS\n", open(stack).read() if os.path.exists(stack) else "none")
    if sys.platform == "darwin": print("NATIVE\n", sh(f"sudo sample {pid} 2 -mayDie 2>/dev/null | head -120"))
t0, n, stuck, times = time.time(), 0, 0, []
while time.time() - t0 < BUDGET:
    d = tempfile.mkdtemp(); os.environ["STACK_FILE"] = f"{d}/stack.txt"
    os.environ["MPLCONFIGDIR"] = f"{d}/mpl" if COLD else os.path.join(tempfile.gettempdir(), "mplwarm")
    st = {"cell": None, "since": time.time(), "done": False, "hit": False}
    def start(cell, cell_index): st.update(cell=cell_index, since=time.time())
    c = NotebookClient(nbformat.read(NB, 4), timeout=LIMIT * 2, kernel_name="python3", on_cell_start=start)
    def watch():
        while not st["done"]:
            time.sleep(0.5)
            if time.time() - st["since"] > LIMIT and not st["hit"]:
                st["hit"] = True; print(f"run {n} cell {st['cell']} over {LIMIT}s"); dump(c.km.provisioner.pid, f"{d}/stack.txt")
    w = threading.Thread(target=watch); w.start(); s = time.time()
    try: c.execute()
    except Exception as e: print("run", n, type(e).__name__, str(e)[-200:])
    st["done"] = True; w.join(); times.append(time.time() - s); n += 1; stuck += st["hit"]; shutil.rmtree(d, ignore_errors=True)
times.sort(); print(f"RESULT {'cold' if COLD else 'warm'} runs={n} stuck={stuck} median={times[n//2]:.1f}s max={times[-1]:.1f}s")
