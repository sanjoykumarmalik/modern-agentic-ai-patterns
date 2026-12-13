import ctypes as c
import errno, json, os, resource, socket, sys

def restrict():
    resource.setrlimit(resource.RLIMIT_CPU,(1,1))
    resource.setrlimit(resource.RLIMIT_AS,(128*1024*1024,)*2)
    resource.setrlimit(resource.RLIMIT_FSIZE,(0,0))
    lib=c.CDLL("libseccomp.so.2")
    lib.seccomp_init.argtypes=[c.c_uint32]
    lib.seccomp_init.restype=c.c_void_p
    lib.seccomp_syscall_resolve_name.argtypes=[c.c_char_p]
    lib.seccomp_rule_add.argtypes=[c.c_void_p,c.c_uint32,c.c_int,c.c_uint]
    lib.seccomp_load.argtypes=[c.c_void_p]
    ctx=lib.seccomp_init(0x00050000 | errno.EPERM)
    if not ctx:
        raise RuntimeError("filter init")
    allowed="read write close exit exit_group brk mmap munmap mremap mprotect futex rt_sigreturn rt_sigaction rt_sigprocmask clock_gettime getpid gettid madvise fstat newfstatat lseek"
    for name in allowed.split():
        nr=lib.seccomp_syscall_resolve_name(name.encode())
        if nr<0 or lib.seccomp_rule_add(ctx,0x7fff0000,nr,0):
            raise RuntimeError("filter rule")
    if lib.seccomp_load(ctx):
        raise RuntimeError("filter load")

if os.path.exists("/workspace") or os.path.exists("/home"):
    raise RuntimeError("unexpected mount")
restrict()
for probe in (lambda:socket.socket(), lambda:open("/worker.py","rb")):
    try:
        probe()
    except PermissionError:
        continue
    raise RuntimeError("unexpected capability")
job=json.loads(sys.stdin.buffer.read(1024))
fn={"sum":sum,"maximum":max}[job["op"]]
print(fn(job["values"]))
