import subprocess, os, sys
SRC='full3x.png'; OUT=sys.argv[1]; os.makedirs(OUT, exist_ok=True)
def ff(args): subprocess.run(['ffmpeg','-loglevel','error','-y']+args, check=True)
def crop(name, x0,y0,x1,y1, outw, fmt='jpg', stretch_w=None, q=4):
    # design (1x) coords -> 3x source
    w=(x1-x0)*3; h=(y1-y0)*3
    vf=f'crop={w}:{h}:{x0*3}:{y0*3}'
    if stretch_w: vf+=f',scale={stretch_w*3}:{h}'
    vf+=f',scale={outw}:-2:flags=lanczos'
    out=f'{OUT}/{name}.{fmt}'
    if fmt=='jpg': ff(['-i',SRC,'-vf',vf+',format=yuvj444p','-q:v',str(q),out])
    else: ff(['-i',SRC,'-vf',vf,out])
    return out
def flat(name, src, outw):
    out=f'{OUT}/{name}.jpg'
    ff(['-f','lavfi','-i','color=white:s=16x16','-i',src,'-filter_complex',
        f'[0][1]scale2ref[bg][fg];[bg][fg]overlay=format=auto,scale={outw}:-2:flags=lanczos,format=yuvj444p','-frames:v','1','-q:v','3',out])
    return out
f=670/1224
crop('a-logo',40,14,160,64,216,'png')
crop('b-hero',28,80,1252,625,1340)
crop('c-intro-head',160,720,810,868,int(650*f*3),'jpg')
crop('c-intro-stamp',840,669,1252,1019,int(412*f*3)+1)
crop('c-intro-barcode',59,715,115,990,int(56*f*3),'png')
for n,(y0,y1),side in [('1',(1146,1536),'R'),('2',(1704,2094),'L'),('3',(2234,2624),'R'),('4',(2764,3154),'L')]:
    if side=='R':
        crop(f'd{n}-photo',28,y0,640,y1,1005); crop(f'd{n}-panel',640,y0,1252,y1,1005)
    else:
        crop(f'd{n}-panel',28,y0,646,y1,1014)
        if n=='4': crop(f'd{n}-photo',646,y0,1234,y1,996,stretch_w=606)
        else: crop(f'd{n}-photo',646,y0,1252,y1,996)
crop('e-reels-top',28,3229,1252,3388,1340)
crop('e-reels-bot',28,3540,1252,3618,1340)
ff(['-i',SRC,'-filter_complex',"[0]crop=3672:6:84:10158,scale=3672:456,boxblur=6:1[a];[0]crop=3672:6:84:10620,scale=3672:456,boxblur=6:1[b];[a][b]blend=all_expr='A*(1-Y/H)+B*(Y/H)',scale=1340:-2,format=yuvj444p",'-q:v','5',f'{OUT}/e-reels-mid.jpg'])
crop('f-yt-head',476,3660,804,3700,int(328*f*3),'jpg')
crop('f-yt-thumb',28,3737,1252,4027,1340)
crop('g-nm-head',356,4346,1076,4400,int(720*f*3),'jpg')
crop('h-cta-head',296,4692,1000,4815,int(704*f*3),'jpg')
crop('h-cta-top',28,4635,1252,4692,1340)
crop('h-cta-plane',28,4930,472,5074,int(444*f*3),'jpg')
crop('h-cta-btn',472,4930,808,5030,int(336*f*3),'png')
crop('h-cta-stripes',808,4930,1252,5074,int(444*f*3),'jpg')
for i,x in enumerate(range(358,921,101)):
    crop(f'i-s{i+1}',x,5232,x+57,5289,108,'png')
for k,fn in [('t1','h-THISED.png'),('t2','h-THEBES.png'),('t3','h-SOMEPL.png'),('t4','h-HOLIDA.png')]:
    import json
    wpx=int(subprocess.run(['sips','-g','pixelWidth',fn],capture_output=True,text=True).stdout.split()[-1])
    flat(k,fn,int(wpx/3*f*3))
