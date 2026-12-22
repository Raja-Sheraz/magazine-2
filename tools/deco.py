# enlarge the small centred decoration (first small ink band in the centre) of a slice, bottom-anchored
import sys, numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
src,out,f=sys.argv[1],sys.argv[2],float(sys.argv[3])
im=Image.open(src).convert('RGB'); a=np.asarray(im).astype(int); H,W,_=a.shape
x0,x1=int(W*.3),int(W*.7)
c=a[:,x0:x1]
med=np.median(c,axis=1)[:,None,:]
ink=(np.abs(c-med).max(axis=2)>45)
rows=ink.any(axis=1)
y=0;found=None
while y<H:
    if rows[y]:
        s=y
        while y<H and rows[y]: y+=1
        cols=np.where(ink[s:y].any(axis=0))[0]
        w=cols[-1]-cols[0]+1
        if w<0.3*W and (y-s)<0.45*H and (y-s)>3:
            found=(s,y,cols[0]+x0,cols[-1]+x0+1); break
    else: y+=1
if not found: print('NO DECO',src); im.save(out); sys.exit()
t,b,l,r=found; pad=2
t,b,l,r=max(t-pad,0),min(b+pad,H),l-pad,r+pad
patch=im.crop((l,t,r,b))
bg=tuple(int(v) for v in med[max(t-1,0),0])
nw,nh=round((r-l)*f),round((b-t)*f)
big=patch.resize((nw,nh),Image.LANCZOS)
im.paste(bg,(l,t,r,b))
cx=(l+r)//2; nt=b-nh
if nt<0: print("shift down",-nt); nt=0
im.paste(big,(cx-nw//2,nt))
# add breathing room above the decoration: restore the space it grew into + extra
import numpy as _np
k=(nh-(b-t))+round(float(sys.argv[4]) if len(sys.argv)>4 else 0)
if k>0 and nt>0:
    A=_np.asarray(im).astype(int); best=None
    for r in range(nt-2, max(0,nt-400), -1):
        e=int(W*0.04); clean=True
        for rr in range(max(0,r-15),min(nt,r+16)):
            row=A[rr]; med=_np.median(row,axis=0); inkx=_np.where(_np.abs(row-med).max(axis=1)>6)[0]
            if not all((x<e or x>=W-e) for x in inkx): clean=False; break
        same=(_np.abs(A[r]-A[r+1]).max(axis=1)>6).sum()==0
        if clean and same: best=(r,0); break
    if best is None: print('no clean row, skip insert'); 
    else:
        r=best[0]; print('insert',k,'rows at',r+1)
        A=_np.concatenate([A[:r+1],_np.repeat(A[r:r+1],k,axis=0),A[r+1:]]).astype(_np.uint8); im=Image.fromarray(A)
im.save(out); print(src,'deco',(t,b,l,r),'->',nh,'top',nt)
