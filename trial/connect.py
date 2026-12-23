"""Open many short loopback connections and count connect() errors, with and without SO_RANDOMIZE_PORT."""
import socket, sys, threading, time, collections
SO_RANDOMIZE_PORT = 0x3005
mode, budget = sys.argv[1], float(sys.argv[2])
srv = socket.socket(); srv.bind(("127.0.0.1", 0)); srv.listen(512)
def serve():
    while True:
        try: c, _ = srv.accept(); c.recv(1); c.close()
        except OSError: pass
threading.Thread(target=serve, daemon=True).start()
errs, ports, n, t0, first = collections.Counter(), set(), 0, time.time(), None
while time.time() - t0 < budget:
    s = socket.socket()
    try:
        if mode == "random": s.setsockopt(socket.SOL_SOCKET, SO_RANDOMIZE_PORT, 1)
        s.connect(srv.getsockname()); ports.add(s.getsockname()[1]); s.send(b"x"); s.recv(1)
    except OSError as e:
        errs[getattr(e, "winerror", None) or e.errno] += 1
        first = first or n
    finally: s.close()
    n += 1
    time.sleep(0.004)
print(f"RESULT {mode} connects={n} errors={dict(errs)} first_error_at={first} distinct_ports={len(ports)} range={min(ports)}-{max(ports)}")
