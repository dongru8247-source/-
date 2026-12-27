#!/usr/bin/env python3
"""Report largest entries in a directory. Read-only."""
import argparse, os, sys
def scan(root, top=20):
    rows=[]
    for name in os.listdir(root):
        p=os.path.join(root,name)
        try:
            size=sum(os.path.getsize(os.path.join(d,f)) for d,_,fs in os.walk(p) for f in fs) if os.path.isdir(p) and not os.path.islink(p) else os.path.getsize(p)
        except OSError:
            continue
        rows.append((size,p))
    return sorted(rows,reverse=True)[:top]
def fmt(n):
    for u in "BKMGT":
        if n<1024: return f"{n:.1f}{u}"
        n/=1024
    return f"{n:.1f}P"
def main(argv=None):
    a=argparse.ArgumentParser(description="Show largest files/folders, read-only")
    a.add_argument("path",nargs="?",default=".")
    a.add_argument("-n","--top",type=int,default=20)
    x=a.parse_args(argv)
    for s,p in scan(x.path,x.top): print(f"{fmt(s):>9}  {p}")
    return 0
if __name__=="__main__": sys.exit(main())
