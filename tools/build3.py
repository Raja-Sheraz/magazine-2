# Issue 02 "light lock" build: every colour sits in an image, so Gmail dark mode has nothing to recolour.
import os, shutil, sys, json, subprocess
OUT=sys.argv[1]; IMG=sys.argv[2]; MODE=sys.argv[3] if len(sys.argv)>3 else 'html'
U='utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign=issue-02'
def t(url): return url+('&amp;' if '?' in url else '?')+U
HOME=t('https://trvler.co')
BLOG={1:t('https://trvler.co/blog/why-coffee-tastes-better-on-vacation-7-real-reasons-nobody-talks-about'),
      2:t('https://trvler.co/blog/the-world-s-best-night-markets-a-guide-to-street-food-culture-and-after-dark-exploration'),
      3:t('https://trvler.co/blog/wonderfruit-2026-the-thailand-festival-combining-music-art-food-and-sustainable-travel'),
      4:t('https://trvler.co/blog/european-winter-travel-disruptions-13-airports-travellers-should-watch-in-december-2026')}
REELS='https://www.youtube.com/@trvler-co/shorts'
YTVIDEO='https://www.youtube.com/@trvler-co/videos'
YTSUB='https://www.youtube.com/@trvler-co?sub_confirmation=1'
MAG=t('https://trvler.co/magazine')

# ---------- images made from HTML (text, box corners, edge tiles, colour swatches) ----------
SPEC=[]
def spec(name,html,width=None,bg='transparent',dpr=2,height=None):
    SPEC.append(dict(name=name,html=html,width=width,bg=bg,dpr=dpr,height=height))
COL={'fff':'#FFFFFF','fafafa':'#FAFAFA','f7f7f7':'#F7F7F7','navy':'#003D6F','reel':'#0F0D08'}
for k,c in COL.items(): spec('bg-'+k,'',8,c,1,8)
def frame_parts(key,r,bw,bc,inside,outside,dashed=False,period=8):
    # corners (solid arc), top/bottom tiles, left/right tiles
    for corner in ('tl','tr','bl','br'):
        lx=-r if corner[1]=='r' else 0; ty=-r if corner[0]=='b' else 0
        spec(f'{key}-{corner}',f'<div style="position:relative;width:{r}px;height:{r}px;overflow:hidden;background:{outside}"><div style="position:absolute;left:{lx}px;top:{ty}px;width:{2*r}px;height:{2*r}px;box-sizing:border-box;border:{bw}px solid {bc};border-radius:{r}px;background:{inside}"></div></div>',r,outside,3,r)
    if dashed:
        line=f'background:repeating-linear-gradient(90deg,{bc} 0 {period//2}px,transparent {period//2}px {period}px)'
        vline=f'background:repeating-linear-gradient(180deg,{bc} 0 {period//2}px,transparent {period//2}px {period}px)'
        tw=period
    else:
        line=f'background:{bc}'; vline=f'background:{bc}'; tw=4
    spec(f'{key}-t',f'<div style="height:{bw}px;{line}"></div>',tw,inside,1,r)
    spec(f'{key}-b',f'<div style="height:{r-bw}px"></div><div style="height:{bw}px;{line}"></div>',tw,inside,1,r)
    spec(f'{key}-l',f'<div style="width:{bw}px;height:{tw}px;{vline}"></div>',r,inside,1,tw)
    spec(f'{key}-r',f'<div style="width:{bw}px;height:{tw}px;margin-left:{r-bw}px;{vline}"></div>',r,inside,1,tw)
frame_parts('fi',18,2,'#D7D7D7','#FAFAFA','#FAFAFA')            # intro box
frame_parts('fn',12,2,'#C4C4C4','#F7F7F7','#FFFFFF',dashed=True) # never-miss box
frame_parts('fy',14,1,'#E5E7EB','#FFFFFF','#FFFFFF')            # youtube card (bottom + sides)
spec('div-v','<div style="width:2px;height:8px;background:repeating-linear-gradient(180deg,#9B9B9B 0 4px,transparent 4px 8px)"></div>',2,'#FAFAFA',1,8)
spec('line-e5','',4,'#E5E7EB',1,1)
spec('line-f3','',4,'#F3F4F6',1,1)

P14="font-family:Poppins,Arial,sans-serif;font-size:14px;line-height:21px"
RB="font-family:Roboto,Arial,sans-serif;font-size:15px;line-height:22px"
INTER="font-family:Inter,Arial,sans-serif"
TXT={}
def text(name,html,w,bg,alt): spec(name,html,w,bg,2); TXT[name]=(w,alt)
intro="From Toronto to Texas to Dubai, you&rsquo;ve read, shared and packed your bags with us. Happy holidays, safe flights and a very good new year from all of us at TRVLER.co."
text('x-intro',f'<p style="margin:0;{P14};color:#2F2F2F">{intro}</p>',300,'#FAFAFA',intro)
reels="Short on time? Our reels are travel in bite-size pieces: the fix for a missed connection, the street snack worth the queue, the view that justifies the 5 a.m. alarm. Watch one with your coffee. We can&rsquo;t promise you&rsquo;ll stop at one."
text('x-reels',f'<p style="margin:0;{P14};color:#FFFFFF;text-align:center">{reels}</p><p style="margin:12px 0 2px;font-family:\'Barlow Condensed\',Arial,sans-serif;font-weight:700;font-size:14px;line-height:16px;letter-spacing:1px;color:#FF2E93;text-align:center;text-decoration:underline">WATCH OUR REELS &rarr;</p>',330,'transparent',reels+' Watch our reels.')
yt_t="5 Winter Travel Problems and How to Fix Them Fast"; yt_d="Real travel problems, real fixes, no fluff. Press play before your next trip."
text('x-yt',f'<p style="margin:0;{INTER};font-size:11px;line-height:16px;color:#64748B"><span style="color:#FF2A7A;font-weight:600;letter-spacing:.3px">4K DOCUMENTARY</span>&nbsp; &bull; &nbsp;84K Views&nbsp; &bull; &nbsp;Premiered 3 days ago</p><p style="margin:6px 0 0;{INTER};font-weight:700;font-size:17px;line-height:24px;color:#0C2D48">{yt_t}</p><p style="margin:4px 0 0;{INTER};font-size:14px;line-height:21px;color:#475569">{yt_d}</p>',330,'#FFFFFF',yt_t+'. '+yt_d)
text('x-yt-ch',f'<table cellpadding=0 cellspacing=0><tr><td style="width:28px;height:28px;border-radius:14px;background:#0C2D48;color:#fff;{INTER};font-size:10px;font-weight:700;text-align:center">TR</td><td style="padding-left:10px;{INTER};font-size:12px;font-weight:600;color:#334155">Trvler.co</td></tr></table>',None,'#FFFFFF','Trvler.co')
text('x-yt-watch',f'<div style="{INTER};font-size:12px;font-weight:700;letter-spacing:.6px;color:#FF2A7A;line-height:28px">WATCH ON YOUTUBE &#8599;</div>',None,'#FFFFFF','Watch on YouTube')
nm="Delayed flights, lost bags, confusing visas, overpriced airport coffee: we tackle the problems every traveller hits, one video at a time. Subscribe so the next fix lands before you need it."
text('x-nm',f'<p style="margin:0;{RB};color:#003D6F;text-align:center">{nm}</p>',330,'#F7F7F7',nm)
text('x-nm-btn','<div style="display:inline-block;background:#F53685;border-radius:8px;padding:12px 24px;font-family:\'Plus Jakarta Sans\',Arial,sans-serif;font-weight:600;font-size:13px;line-height:18px;color:#fff">SUBSCRIBE ON YOUTUBE &rarr;</div>',None,'#F7F7F7','Subscribe on YouTube')
cta="Destination guides, festival calendars, honest tips and the occasional strong opinion about airport coffee. Your next trip is probably already on TRVLER.co; you just haven&rsquo;t read it yet."
text('x-cta',f'<p style="margin:0;{RB};color:#FFFFFF;text-align:center">{cta}</p>',330,'#003D6F',cta)
fr1="Got This From A Friend? Lucky Them, And Now Lucky You."
text('x-friend',f'<p style="margin:0;font-family:\'Plus Jakarta Sans\',Arial,sans-serif;font-weight:600;font-size:15px;line-height:22px;color:#003D6F;text-align:center">{fr1}<br>Subscribe To The <span style="color:#FF2E93">TRVLER.Co Magazine &rarr;</span></p>',330,'#FFFFFF',fr1+' Subscribe to The TRVLER.co Magazine.')
legal="You&rsquo;re receiving this email because you subscribed to The Trvler.co Magazine or requested updates from Trvler.co. Travel information may change, so please confirm important details with the relevant official provider before making plans."
text('x-legal',f'<p style="margin:0;font-family:Arial,sans-serif;font-size:13px;line-height:20px;color:#6B7280;text-align:center">{legal}</p>',330,'#FFFFFF',legal)
for k,lab in (('x-l1','Privacy Policy'),('x-l2','Terms of Use'),('x-l3','Contact Us')):
    text(k,f'<div style="font-family:Arial,sans-serif;font-size:13px;line-height:20px;color:#003D6F;text-decoration:underline">{lab}</div>',None,'#FFFFFF',lab)
text('x-dot','<div style="font-family:Arial,sans-serif;font-size:13px;line-height:20px;color:#003D6F;padding:0 8px">&bull;</div>',None,'#FFFFFF','')

if MODE=='spec':
    json.dump(SPEC,open(OUT,'w')); sys.exit()

# ---------- HTML ----------
os.makedirs(OUT+'/img', exist_ok=True)
for f in os.listdir(IMG): shutil.copy2(IMG+'/'+f, OUT+'/img/'+f)
def size(f):
    o=subprocess.run(['sips','-g','pixelWidth','-g','pixelHeight',f'{OUT}/img/{f}'],capture_output=True,text=True).stdout.split()
    return int(o[-3]),int(o[-1])
def lk(c):
    k={v:k for k,v in COL.items()}[c]
    return f'bgcolor="{c}" background="img/bg-{k}.png" style="background-color:{c};background-image:url(\'img/bg-{k}.png\');'
def tile(f,c):
    return f'bgcolor="{c}" background="img/{f}.png" style="background-color:{c};background-image:url(\'img/{f}.png\');'
def img(src,w,alt,maxw=None,extra=''):
    return (f'<img src="img/{src}" width="{w}" alt="{alt}" style="display:block;width:100%;max-width:{maxw or w}px;'
            f'height:auto;border:0;margin:0 auto;{extra}">')
def fix(src,alt,extra=''):  # fixed-size image (corners, small text) at its 1x size
    w,h=size(src); d=3 if src[:2] in ('fi','fn','fy') else (1 if src.startswith(('bg-','line','div')) else 2)
    return f'<img src="img/{src}" width="{w//d}" height="{h//d}" alt="{alt}" style="display:block;width:{w//d}px;height:{h//d}px;border:0;margin:0;{extra}">'
def timg(name,extra='margin:0 auto;'):
    w,alt=TXT[name]; pw,_=size(name+'.png'); w=w or pw//2
    return f'<img src="img/{name}.png" width="{w}" alt="{alt}" style="display:block;width:100%;max-width:{w}px;height:auto;border:0;{extra}">'
def link(href,inner,title=''):
    return f'<a href="{href}" target="_blank" title="{title}" style="text-decoration:none;">{inner}</a>'
def row(inner,pad='0',bg='#FFFFFF'):
    return f'''      <tr><td align="center" {lk(bg)}padding:{pad};">
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" align="center" style="width:100%;max-width:700px;border-collapse:collapse;">
          <tr><td class="gut" align="center" {lk(bg)}padding:0 15px;">
{inner}
          </td></tr>
        </table>
      </td></tr>
'''
def centered(src,w,alt,href=None):
    i=img(src,w,alt)
    if href: i=link(href,i,alt)
    return f'''            <table role="presentation" width="{w}" cellpadding="0" cellspacing="0" border="0" align="center" style="width:100%;max-width:{w}px;border-collapse:collapse;">
              <tr><td align="center" style="font-size:0;line-height:0;">{i}</td></tr>
            </table>'''
def frame(key,r,inside,content,pad,top=True):
    T=f'''              <tr><td width="{r}" style="width:{r}px;font-size:0;line-height:0;">{fix(key+'-tl.png','')}</td><td height="{r}" {tile(key+'-t',inside)}font-size:0;line-height:0;">&nbsp;</td><td width="{r}" style="width:{r}px;font-size:0;line-height:0;">{fix(key+'-tr.png','')}</td></tr>''' if top else ''
    return f'''            <table role="presentation" width="670" cellpadding="0" cellspacing="0" border="0" align="center" style="width:100%;max-width:670px;border-collapse:collapse;">
{T}
              <tr><td width="{r}" {tile(key+'-l',inside)}width:{r}px;font-size:0;line-height:0;">&nbsp;</td><td align="center" {lk(inside)}padding:{pad};">
{content}
              </td><td width="{r}" {tile(key+'-r',inside)}width:{r}px;font-size:0;line-height:0;">&nbsp;</td></tr>
              <tr><td width="{r}" style="width:{r}px;font-size:0;line-height:0;">{fix(key+'-bl.png','')}</td><td height="{r}" {tile(key+'-b',inside)}font-size:0;line-height:0;">&nbsp;</td><td width="{r}" style="width:{r}px;font-size:0;line-height:0;">{fix(key+'-br.png','')}</td></tr>
            </table>'''
def card(n, panel_left, wl, wr, alt):
    photo=link(BLOG[n],img(f'd{n}-photo.jpg',wr if panel_left else wl,alt),alt)
    panel=link(BLOG[n],img(f'd{n}-panel.jpg',wl if panel_left else wr,alt),alt)
    wp, wq = (wr, wl) if panel_left else (wl, wr)
    d='rtl' if panel_left else 'ltr'
    return f'''            <table role="presentation" width="670" cellpadding="0" cellspacing="0" border="0" align="center" style="width:100%;max-width:670px;border-collapse:collapse;">
              <tr><td align="center" dir="{d}" style="font-size:0;line-height:0;text-align:center;">
                <!--[if mso]><table role="presentation" width="670" cellpadding="0" cellspacing="0" border="0" dir="{d}"><tr><td width="{wp}" valign="top" dir="ltr"><![endif]-->
                <div class="col" dir="ltr" style="display:inline-block;width:100%;max-width:{wp}px;vertical-align:top;">{photo}</div>
                <!--[if mso]></td><td width="{wq}" valign="top" dir="ltr"><![endif]-->
                <div class="col" dir="ltr" style="display:inline-block;width:100%;max-width:{wq}px;vertical-align:top;">{panel}</div>
                <!--[if mso]></td></tr></table><![endif]-->
              </td></tr>
            </table>'''

P=[]
P.append(row(f'''            <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;">
              <tr><td align="left" style="padding:10px 0 9px 7px;font-size:0;line-height:0;">{link(HOME,img('a-logo.png',72,'TRVLER.CO',72,'margin:0;'),'TRVLER.CO')}</td></tr>
            </table>'''))
P.append(row(centered('b-hero.jpg',670,'Welcome to The Trvler.co Magazine',HOME)))
intro_inner=f'''                <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;"><tr>
                  <td width="34" valign="middle" style="width:34px;font-size:0;line-height:0;">{img('c-intro-barcode.png',30,'',30,'margin:0;')}</td>
                  <td width="2" {tile('div-v','#FAFAFA')}width:2px;font-size:0;line-height:0;">&nbsp;</td>
                  <td valign="middle" {lk('#FAFAFA')}padding:2px 0 2px 18px;font-size:0;line-height:0;text-align:left;">
                    <!--[if mso]><table role="presentation" width="560" cellpadding="0" cellspacing="0" border="0"><tr><td width="340" valign="middle"><![endif]-->
                    <div class="col" style="display:inline-block;width:100%;max-width:340px;vertical-align:middle;">
                      {img('c-intro-head.jpg',340,'Edition two, and you&rsquo;re still here. Thank you for travelling with us this year',340,'margin:0;')}
                      <div style="height:12px;line-height:12px;font-size:0;">&nbsp;</div>
                      {timg('x-intro','margin:0;')}
                    </div>
                    <!--[if mso]></td><td width="220" valign="middle"><![endif]-->
                    <div class="mhide" style="display:inline-block;width:100%;max-width:220px;vertical-align:middle;">{img('c-intro-stamp.jpg',220,'',220)}</div>
                    <!--[if mso]></td></tr></table><![endif]-->
                  </td>
                </tr></table>'''
P.append(row(frame('fi',18,'#FAFAFA',intro_inner,'0'),'22px 0 21px','#FAFAFA'))
heads={1:('t1.jpg',413,'This edition&rsquo;s theme is savour the season'),
       2:('t2.jpg',358,'The best meals are the ones you eat standing up'),
       3:('t3.jpg',386,'Some places aren&rsquo;t meant to be rushed'),
       4:('t4.jpg',362,'Holiday plans, meet winter weather')}
alts={1:'Why coffee tastes better on vacation. That holiday flat white in Lisbon wasn&rsquo;t magic. Here are the 7 reasons, and how to bring the feeling home. Read the 7 reasons.',
      2:'The world&rsquo;s best night markets. From Taipei&rsquo;s Raohe to Marrakech&rsquo;s Jemaa el-Fnaa and the Queens Night Market, here are 10 markets where cities come alive after dark. Find your night market.',
      3:'Wonderfruit: Thailand&rsquo;s festival for the curious. Five days of music, art and food in a field near Pattaya. Here&rsquo;s how to be first in line for 2027. Plan for Wonderfruit 2027.',
      4:'13 European airports to watch this December. Snow and ice slowed 13 European airports this month. Here&rsquo;s how to keep your holiday on track. Read before you fly.'}
for n in (1,2,3,4):
    s,w,a=heads[n]
    P.append(row(centered(s,w,a),'15px 0 0' if n==1 else '22px 0 0'))
    left = n in (2,4)
    P.append(row(card(n,left,338 if left else 335,332 if left else 335,alts[n]),'22px 0 0' if n==1 else '20px 0 0'))
P.append(row(f'''            <table role="presentation" width="670" cellpadding="0" cellspacing="0" border="0" align="center" style="width:100%;max-width:670px;border-collapse:collapse;">
              <tr><td style="font-size:0;line-height:0;">{link(REELS,img('e-reels-top.jpg',670,'60 seconds of wanderlust'),'Watch our reels')}</td></tr>
              <tr><td align="center" bgcolor="#0F0D08" background="img/e-reels-mid.jpg" style="padding:4px 16px 8px;background-color:#0F0D08;background-image:url('img/e-reels-mid.jpg');background-size:100% 100%;background-position:center;">{link(REELS,timg('x-reels'),'Watch our reels')}</td></tr>
              <tr><td style="font-size:0;line-height:0;">{link(REELS,img('e-reels-bot.jpg',670,''),'Watch our reels')}</td></tr>
            </table>''','41px 0 0'))
P.append(row(f'''            {img('f-yt-head.jpg',180,'Watch on YouTube')}
            <div style="height:9px;line-height:9px;font-size:0;">&nbsp;</div>
            <img src="img/line-e5.png" width="670" height="1" alt="" style="display:block;width:100%;max-width:670px;height:1px;border:0;">''','26px 0 0'))
yt_inner=f'''                <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;">
                  <tr><td align="left" style="padding:0 0 12px;font-size:0;line-height:0;">{link(YTVIDEO,timg('x-yt','margin:0;'),'Watch on YouTube')}</td></tr>
                  <tr><td style="font-size:0;line-height:0;"><img src="img/line-f3.png" width="640" height="1" alt="" style="display:block;width:100%;max-width:640px;height:1px;border:0;"></td></tr>
                  <tr><td style="padding-top:10px;font-size:0;line-height:0;">
                    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;"><tr>
                      <td align="left" valign="middle" style="font-size:0;line-height:0;">{fix('x-yt-ch.png','Trvler.co')}</td>
                      <td align="right" valign="middle" style="font-size:0;line-height:0;">{link(YTVIDEO,fix('x-yt-watch.png','Watch on YouTube','margin:0 0 0 auto;'),'Watch on YouTube')}</td>
                    </tr></table>
                  </td></tr>
                </table>'''
P.append(row(f'''            {link(YTVIDEO,img('f-yt-thumb.jpg',670,'5 Winter Travel Problems and How to Fix Them Fast - watch on YouTube'),'Watch on YouTube')}
{frame('fy',14,'#FFFFFF',yt_inner,'12px 0 0',top=False)}''','26px 0 0'))
nm_inner=f'''                {img('g-nm-head.jpg',394,'Never miss a travel fix',394)}
                <div style="height:12px;line-height:12px;font-size:0;">&nbsp;</div>
                {timg('x-nm')}
                <div style="height:16px;line-height:16px;font-size:0;">&nbsp;</div>
                {link(YTSUB,fix('x-nm-btn.png','Subscribe on YouTube','margin:0 auto;'),'Subscribe on YouTube')}'''
P.append(row(frame('fn',12,'#F7F7F7',nm_inner,'10px 6px 8px'),'48px 0 0'))
P.append(row(f'''            <table role="presentation" width="670" cellpadding="0" cellspacing="0" border="0" align="center" style="width:100%;max-width:670px;border-collapse:collapse;">
              <tr><td style="font-size:0;line-height:0;">{img('h-cta-top.jpg',670,'')}</td></tr>
              <tr><td align="center" {lk('#003D6F')}padding:0 18px;font-size:0;line-height:0;">
                {img('h-cta-head.jpg',385,'Discover more stories from around the world',385)}
                <div style="height:12px;line-height:12px;font-size:0;">&nbsp;</div>
                {timg('x-cta')}
                <div style="height:6px;line-height:6px;font-size:0;">&nbsp;</div>
              </td></tr>
              <tr><td {lk('#003D6F')}font-size:0;line-height:0;">
                <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;"><tr>
                  <td valign="bottom" style="font-size:0;line-height:0;">{img('h-cta-plane.jpg',243,'',243,'margin:0;')}</td>
                  <td width="184" valign="top" align="center" style="width:184px;min-width:184px;font-size:0;line-height:0;">{link(HOME,img('h-cta-btn.png',184,'Explore TRVLER.CO',184),'Explore TRVLER.CO')}</td>
                  <td valign="bottom" style="font-size:0;line-height:0;">{img('h-cta-stripes.jpg',243,'',243,'margin:0 0 0 auto;')}</td>
                </tr></table>
              </td></tr>
            </table>''','30px 0 0'))
icons=[('i-s1.png','Facebook','https://www.facebook.com/trvler.co'),('i-s2.png','Instagram','https://www.instagram.com/trvler.co/'),
       ('i-s3.png','TikTok','https://www.tiktok.com/@trvler.co'),('i-s4.png','YouTube','https://www.youtube.com/@trvler-co'),
       ('i-s5.png','X','https://x.com/Trvler_co'),('i-s6.png','Pinterest','https://ca.pinterest.com/trvlerco/')]
ic=''.join(f'<td style="padding:0 9px;font-size:0;line-height:0;">{link(u,img(s,36,a,36,"margin:0;"),a)}</td>' for s,a,u in icons)
P.append(row(f'''            {link(MAG,timg('x-friend'),'Subscribe to The TRVLER.co Magazine')}
            <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:18px auto 0;border-collapse:collapse;"><tr>{ic}</tr></table>''','41px 0 0'))
P.append(row(f'''            {link(HOME,timg('x-legal'),'Trvler.co')}
            <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:12px auto 0;border-collapse:collapse;"><tr>
              <td style="font-size:0;line-height:0;">{link(t('https://trvler.co/privacy-policy'),fix('x-l1.png','Privacy Policy'),'Privacy Policy')}</td>
              <td style="font-size:0;line-height:0;">{fix('x-dot.png','')}</td>
              <td style="font-size:0;line-height:0;">{link(t('https://trvler.co/terms-and-conditions'),fix('x-l2.png','Terms of Use'),'Terms of Use')}</td>
              <td style="font-size:0;line-height:0;">{fix('x-dot.png','')}</td>
              <td style="font-size:0;line-height:0;">{link(t('https://trvler.co/contact'),fix('x-l3.png','Contact Us'),'Contact Us')}</td>
            </tr></table>''','32px 0 32px'))

html=f'''<!doctype html>
<html lang="en" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="x-apple-disable-message-reformatting">
<meta name="color-scheme" content="light only">
<meta name="supported-color-schemes" content="light only">
<title>The Trvler.co Magazine - Issue 02</title>
<!--[if mso]><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml><![endif]-->
<style>
  :root{{color-scheme:light only;supported-color-schemes:light only}}
  img{{-ms-interpolation-mode:bicubic}}
  a{{text-decoration:none}}
  /* Dark mode: every colour in this email is inside an image (backgrounds are small colour images),
     so Gmail / Outlook dark mode have nothing to recolour. Layout works without this block too. */
  @media only screen and (max-width:719px){{
    .col{{max-width:100%!important;width:100%!important}}
    .col img{{max-width:100%!important;width:100%!important}}
    .gut{{padding-left:12px!important;padding-right:12px!important}}
    .mhide{{display:none!important;max-height:0!important;overflow:hidden!important}}
  }}
</style>
</head>
<body style="margin:0;padding:0;background:#FFFFFF;">
  <div style="display:none;max-height:0;overflow:hidden;opacity:0;mso-hide:all;">From Toronto to Texas to Dubai, you&rsquo;ve read, shared and packed your bags with us.&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" {lk('#FFFFFF')}width:100%;border-collapse:collapse;">
{''.join(P)}  </table>
</body>
</html>
'''
open(OUT+'/index.html','w').write(html)
print(len(html.encode()))
