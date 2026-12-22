import sys,json,base64,io
from PIL import Image,ImageDraw,ImageFont
S=4
def render(lines,size,ls,lh,align,boxw,pad):
    f=ImageFont.truetype('f56.otf',size*S)
    asc,desc=f.getmetrics()
    H=len(lines)*lh+2*pad
    im=Image.new('RGBA',(round(boxw*S),round(H*S)),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i,segs in enumerate(lines):
        chars=[(c,col) for t,col in segs for c in t]
        wid=sum(f.getlength(c)+ls*S for c,_ in chars)-ls*S
        x={'LEFT':0,'CENTER':(boxw*S-wid)/2}[align]
        top=(pad+i*lh)*S+(lh*S-(asc+desc))/2
        for c,col in chars:
            d.text((x,top),c,font=f,fill=col); x+=f.getlength(c)+ls*S
    return im,H
NAVY=(0,61,111,255);PINK=(255,46,147,255);PINKM=(255,59,148,255);WHITE=(255,255,255,255)
jobs={
 'dyt':([[('SUBSCRIBE TO OUR ',NAVY),('YOUTUBE CHANNEL',PINK)]],55,0.9,36,'CENTER',None,14),
 'myt':([[('SUBSCRIBE TO OUR',NAVY)],[('YOUTUBE CHANNEL',PINKM)]],28,0.54,29.7,'CENTER',None,6),
 'mair':([[('13 AIRPORTS THAT',WHITE)],[('TURN INTO WINTER',PINKM)],[('WONDERLANDS',PINKM)]],28,0.6,32.4,'LEFT',292,6),
}
out={}
for k,(lines,size,ls,lh,al,bw,pad) in jobs.items():
    f=ImageFont.truetype('f56.otf',size)
    if bw is None:
        bw=max(sum(f.getlength(c)+ls for t,_ in l for c in t)-ls for l in lines)
        bw=round(bw+2)
    im,H=render(lines,size,ls,lh,al,bw,pad)
    im.save(k+'.png'); b=io.BytesIO(); im.save(b,'PNG',optimize=True)
    out[k]={'w':bw,'h':round(len(lines)*lh,2),'pad':pad,'b64':base64.b64encode(b.getvalue()).decode()}
    print(k,bw,H,len(out[k]['b64']))
json.dump(out,open('heads.json','w'))
