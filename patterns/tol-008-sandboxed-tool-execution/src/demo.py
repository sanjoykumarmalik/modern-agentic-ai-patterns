import json
import subprocess
from pathlib import Path

def run(x, cfg):
    def stop(status):
        return dict(status=status, value=None)

    if type(cfg["seconds"]) is not int or not 1 <= cfg["seconds"] <= 5:
        raise ValueError("bad deadline")
    if (type(x) is not dict or set(x)!={"op","values"}
            or x["op"] not in ("sum","maximum") or type(x["values"]) is not list
            or not 1 <= len(x["values"]) <= 20
            or any(type(n) is not int or not 0 <= n <= 1000 for n in x["values"])):
        return stop("invalid")
    worker = str(Path(__file__).resolve().with_name("worker.py"))
    command = ["/usr/bin/bwrap","--unshare-user","--unshare-pid",
               "--unshare-ipc","--unshare-uts","--die-with-parent","--new-session",
               "--ro-bind","/usr/bin/python3","/python",
               "--ro-bind","/usr/lib","/usr/lib","--symlink","usr/lib","/lib",
               "--ro-bind","/lib64","/lib64","--ro-bind",worker,"/worker.py",
               "--tmpfs","/tmp","--clearenv","--setenv","PYTHONHOME","/usr",
               "--","/python","-I","-S","-B","/worker.py"]
    try:
        r = subprocess.run(command, input=json.dumps(x).encode(),
                           stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                           env={}, close_fds=True, timeout=cfg["seconds"],check=True)
        if len(r.stdout)>32:
            return stop("mismatch")
        value = json.loads(r.stdout)
    except subprocess.TimeoutExpired:
        return stop("timeout")
    except (OSError, subprocess.CalledProcessError, ValueError):
        return stop("isolated_failure")
    expected = sum(x["values"]) if x["op"]=="sum" else max(x["values"])
    if type(value) is not int or value!=expected:
        return stop("mismatch")
    return dict(status="ok",value=value)

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
