"""Linux x86-64 test restrictions for reviewed sources in a disposable tree.
Not a security boundary for hostile programs; run without production access.
"""
import ctypes as c,os,platform,resource,sys
from pathlib import Path

class Ruleset(c.Structure):_fields_=[('fs',c.c_uint64)]
class Allow(c.Structure):
    _pack_=1
    _fields_=[('access',c.c_uint64),('fd',c.c_int)]

def confine(tree,tmp,solver,packages):
    if platform.system()!='Linux' or platform.machine()!='x86_64':raise RuntimeError('Unsupported platform')
    lib=c.CDLL(None,use_errno=True)
    def ok(x):
        if x<0:raise OSError(c.get_errno(),os.strerror(c.get_errno()))
        return x
    if ok(lib.syscall(444,0,0,1))<3:raise RuntimeError('Upgrade kernel')
    mask=(1<<15)-1
    fd=ok(lib.syscall(444,c.byref(Ruleset(mask)),8,0))
    def grant(path,rights):
        obj=os.open(path,os.O_PATH|os.O_CLOEXEC)
        try:ok(lib.syscall(445,fd,1,c.byref(Allow(rights,obj)),0))
        finally:os.close(obj)
    for p in [tree,'/usr/lib','/usr/share/zoneinfo',sys.prefix,packages]:grant(p,4|8)
    for p in ['/etc/ld.so.cache','/etc/localtime','/dev/null','/dev/urandom','/dev/random']:
        if Path(p).exists():grant(p,6 if p=='/dev/null' else 4)
    for p in ['/lib64','/lib']:
        if Path(p).is_dir():grant(p,1|4|8)
    grant(solver,1|4);grant(sys.executable,1|4)
    lean=Path(os.environ['JURIS_LEAN'])
    grant(lean,1|4);grant(lean.parent/'cadical',1|4);grant(lean.parent.parent/'lib',4|8)
    if Path('/proc/self/exe').exists():grant('/proc/self/exe',1|4)
    grant(tmp,mask&~(1|64|512|2048))
    ok(lib.prctl(38,1,0,0,0));ok(lib.syscall(446,fd,0));os.close(fd)
    sec=c.CDLL('libseccomp.so.2');sec.seccomp_init.restype=c.c_void_p
    ctx=c.c_void_p(sec.seccomp_init(0x7fff0000))
    if not ctx.value:raise RuntimeError('Cannot filter')
    for name in ['socket','socketpair','connect','bind','listen','ptrace','process_vm_readv','process_vm_writev','kill','pidfd_open','io_uring_setup','mount','unshare']:
        ok(sec.seccomp_rule_add(ctx,0x50001,ok(sec.seccomp_syscall_resolve_name(name.encode())),0))
    ok(sec.seccomp_load(ctx));sec.seccomp_release(ctx)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0));resource.setrlimit(resource.RLIMIT_CPU,(150,151))
    resource.setrlimit(resource.RLIMIT_FSIZE,(32<<20,32<<20))

if __name__=='__main__':
    tree,tmp,solver,packages=sys.argv[1:5]
    confine(tree,tmp,solver,packages)
    argv=sys.argv[5:]
    os.execv(argv[0],argv)
