import os
if os.environ.get("STACK_FILE") and hasattr(__import__("signal"), "SIGUSR1"):
    import faulthandler, signal
    _f = open(os.environ["STACK_FILE"], "w"); faulthandler.register(signal.SIGUSR1, file=_f, all_threads=True)
