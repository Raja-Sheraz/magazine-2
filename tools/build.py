import os, shutil, sys
OUT=sys.argv[1]; IMG=sys.argv[2]
os.makedirs(OUT+'/img', exist_ok=True)
for f in os.listdir(IMG): shutil.copy2(IMG+'/'+f, OUT+'/img/'+f)
U='utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign=issue-02'
def t(url): return url+('&amp;' if '?' in url else '?')+U
HOME=t('https://trvler.co')
BLOG={1:t('https://trvler.co/blog/why-coffee-tastes-better-on-vacation-7-real-reasons-nobody-talks-about'),
      2:t('https://trvler.co/blog/the-world-s-best-night-markets-a-guide-to-street-food-culture-and-after-dark-exploration'),
      3:t('https://trvler.co/blog/wonderfruit-2026-the-thailand-festival-combining-music-art-food-and-sustainable-travel'),
      4:t('https://trvler.co/blog/european-winter-travel-disruptions-13-airports-travellers-should-watch-in-december-2026')}
REELS='https://www.youtube.com/@trvler-co/shorts'
YTVIDEO='https://www.youtube.com/@trvler-co/videos'   # TODO: real video link
YTSUB='https://www.youtube.com/@trvler-co?sub_confirmation=1'
MAG=t('https://trvler.co/magazine')
SANS="'Poppins',Arial,Helvetica,sans-serif"
ROB="'Roboto',Arial,Helvetica,sans-serif"
INTER="'Inter',Arial,Helvetica,sans-serif"
JAK="'Plus Jakarta Sans',Arial,Helvetica,sans-serif"

def img(src,w,alt,maxw=None,extra=''):
    return (f'<img src="img/{src}" width="{w}" alt="{alt}" style="display:block;width:100%;max-width:{maxw or w}px;'
            f'height:auto;border:0;margin:0 auto;{extra}">')
def link(href,inner,title=''):
    return f'<a href="{href}" target="_blank" title="{title}" style="text-decoration:none;">{inner}</a>'
def row(inner,pad='0',bg='#FFFFFF'):
    return f'''      <tr><td align="center" bgcolor="{bg}" style="padding:{pad};background:{bg};">
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" align="center" style="width:100%;max-width:700px;border-collapse:collapse;">
          <tr><td class="gut" align="center" style="padding:0 15px;">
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

def card(n, panel_left, wl, wr, alt):
    # source order: photo first (shows first on phones); dir=rtl puts photo on the right when panel_left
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
P.append(row(centered('b-hero-v4.jpg',670,'The Trvler.co Magazine. Edition No. 02, Sunday, 20 Dec 2026, Winter Holiday Issue. This is the season to be somewhere else.',HOME)))
intro_text="From Toronto to Texas to Dubai, you&rsquo;ve read, shared and packed your bags with us. Happy holidays, safe flights and a very good new year from all of us at TRVLER.co."
P.append(row(f'''            <table role="presentation" width="670" cellpadding="0" cellspacing="0" border="0" align="center" bgcolor="#FAFAFA" style="width:100%;max-width:670px;border-collapse:separate;border:2px solid #D7D7D7;border-radius:18px;background:#FAFAFA;">
              <tr>
                <td width="44" valign="middle" style="width:44px;padding:0 0 0 10px;font-size:0;line-height:0;">{img('c-intro-barcode.png',30,'',30,'margin:0;')}</td>
                <td valign="middle" style="border-left:2px dashed #9B9B9B;padding:20px 0 20px 18px;font-size:0;line-height:0;text-align:left;">
                  <!--[if mso]><table role="presentation" width="580" cellpadding="0" cellspacing="0" border="0"><tr><td width="356" valign="middle"><![endif]-->
                  <div class="col" style="display:inline-block;width:100%;max-width:356px;vertical-align:middle;">
                    {img('c-intro-head.jpg',356,'Edition two, and you&rsquo;re still here. Thank you for travelling with us this year',356,'margin:0;')}
                    <p style="margin:12px 0 0;padding-right:14px;font-family:{SANS};font-size:14px;line-height:21px;color:#2F2F2F;text-align:left;">{intro_text}</p>
                  </div>
                  <!--[if mso]></td><td width="224" valign="middle"><![endif]-->
                  <div class="mhide" style="display:inline-block;width:100%;max-width:224px;vertical-align:middle;">{img('c-intro-stamp.jpg',224,'',224)}</div>
                  <!--[if mso]></td></tr></table><![endif]-->
                </td>
              </tr>
            </table>''','22px 0 21px','#FAFAFA'))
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
P.append(row(f'''            <table role="presentation" width="670" cellpadding="0" cellspacing="0" border="0" align="center" bgcolor="#0F0D08" style="width:100%;max-width:670px;border-collapse:collapse;background:#0F0D08;">
              <tr><td style="font-size:0;line-height:0;background:#FFFFFF;">{link(REELS,img('e-reels-top.jpg',670,'60 seconds of wanderlust'),'Watch our reels')}</td></tr>
              <tr><td align="center" bgcolor="#0F0D08" background="img/e-reels-mid.jpg" style="padding:4px 22px 6px;background-color:#0F0D08;background-image:url('img/e-reels-mid.jpg');background-size:100% 100%;background-position:center;">
                <p style="margin:0 auto;max-width:540px;font-family:{SANS};font-size:14px;line-height:21px;color:#FFFFFF;text-align:center;">Short on time? Our reels are travel in bite-size pieces: the fix for a missed connection, the street snack worth the queue, the view that justifies the 5 a.m. alarm. Watch one with your coffee. We can&rsquo;t promise you&rsquo;ll stop at one.</p>
                <p style="margin:12px 0 0;font-family:'Barlow Condensed',Arial,Helvetica,sans-serif;font-size:13px;line-height:16px;font-weight:700;letter-spacing:1px;text-align:center;">{link(REELS,'<span style="color:#FF2E93;text-decoration:underline;">WATCH OUR REELS &rarr;</span>')}</p>
              </td></tr>
              <tr><td style="font-size:0;line-height:0;background:#FFFFFF;">{link(REELS,img('e-reels-bot.jpg',670,''),'Watch our reels')}</td></tr>
            </table>''','41px 0 0'))
P.append(row(f'''            <table role="presentation" width="670" cellpadding="0" cellspacing="0" border="0" align="center" style="width:100%;max-width:670px;border-collapse:collapse;">
              <tr><td align="center" style="padding:0 0 9px;border-bottom:1px solid #E5E7EB;font-size:0;line-height:0;">{img('f-yt-head.jpg',180,'Watch on YouTube')}</td></tr>
            </table>''','26px 0 0'))
P.append(row(f'''            <table role="presentation" width="670" cellpadding="0" cellspacing="0" border="0" align="center" style="width:100%;max-width:670px;border-collapse:separate;border:1px solid #E5E7EB;border-radius:14px;">
              <tr><td style="font-size:0;line-height:0;">{link(YTVIDEO,img('f-yt-thumb.jpg',668,'5 Winter Travel Problems and How to Fix Them Fast - watch on YouTube',668,'border-radius:13px 13px 0 0;'),'Watch on YouTube')}</td></tr>
              <tr><td style="padding:14px 14px 0;font-family:{INTER};text-align:left;">
                <p style="margin:0;font-size:11px;line-height:16px;color:#64748B;"><span style="color:#FF2A7A;font-weight:600;letter-spacing:0.3px;text-transform:uppercase;">4K Documentary</span>&nbsp; &bull; &nbsp;84K Views&nbsp; &bull; &nbsp;Premiered 3 days ago</p>
                <p style="margin:6px 0 0;font-size:17px;line-height:24px;font-weight:700;color:#0C2D48;">{link(YTVIDEO,'<span style="color:#0C2D48;">5 Winter Travel Problems and How to Fix Them Fast</span>')}</p>
                <p style="margin:4px 0 0;font-size:14px;line-height:21px;color:#475569;">Real travel problems, real fixes, no fluff. Press play before your next trip.</p>
              </td></tr>
              <tr><td style="padding:12px 14px 14px;">
                <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;border-top:1px solid #F3F4F6;">
                  <tr>
                    <td align="left" valign="middle" style="padding-top:12px;font-family:{INTER};">
                      <table role="presentation" cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;"><tr>
                        <td width="28" height="28" align="center" valign="middle" bgcolor="#0C2D48" style="width:28px;height:28px;border-radius:14px;background:#0C2D48;color:#FFFFFF;font-size:10px;font-weight:700;line-height:28px;">TR</td>
                        <td style="padding-left:10px;font-size:12px;font-weight:600;color:#334155;">Trvler.co</td>
                      </tr></table>
                    </td>
                    <td align="right" valign="middle" style="padding-top:12px;font-family:{INTER};font-size:12px;font-weight:700;letter-spacing:0.6px;">{link(YTVIDEO,'<span style="color:#FF2A7A;">WATCH ON YOUTUBE &#8599;</span>')}</td>
                  </tr>
                </table>
              </td></tr>
            </table>''','26px 0 0'))
P.append(row(f'''            <table role="presentation" width="670" cellpadding="0" cellspacing="0" border="0" align="center" bgcolor="#F7F7F7" style="width:100%;max-width:670px;border-collapse:separate;border:2px dashed #C4C4C4;border-radius:12px;background:#F7F7F7;">
              <tr><td align="center" style="padding:28px 18px 26px;">
                {img('g-nm-head.jpg',394,'Never miss a travel fix',394)}
                <p style="margin:12px auto 0;max-width:530px;font-family:{ROB};font-size:15px;line-height:22px;color:#003D6F;text-align:center;">Delayed flights, lost bags, confusing visas, overpriced airport coffee: we tackle the problems every traveller hits, one video at a time. Subscribe so the next fix lands before you need it.</p>
                <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:16px auto 0;border-collapse:separate;"><tr>
                  <td align="center" bgcolor="#F53685" style="border-radius:8px;background:#F53685;">
                    <a href="{YTSUB}" target="_blank" style="display:inline-block;padding:12px 24px;font-family:{JAK};font-size:13px;line-height:18px;font-weight:600;color:#FFFFFF;text-decoration:none;border-radius:8px;">SUBSCRIBE ON YOUTUBE &rarr;</a>
                  </td></tr></table>
              </td></tr>
            </table>''','48px 0 0'))
P.append(row(f'''            <table role="presentation" width="670" cellpadding="0" cellspacing="0" border="0" align="center" bgcolor="#003D6F" style="width:100%;max-width:670px;border-collapse:separate;border-radius:20px;background:#003D6F;">
              <tr><td align="center" style="padding:30px 18px 0;">
                {img('h-cta-head.jpg',385,'Discover more stories from around the world',385)}
                <p style="margin:12px auto 0;max-width:430px;font-family:{ROB};font-size:15px;line-height:22px;color:#FFFFFF;text-align:center;">Destination guides, festival calendars, honest tips and the occasional strong opinion about airport coffee. Your next trip is probably already on TRVLER.co; you just haven&rsquo;t read it yet.</p>
              </td></tr>
              <tr><td style="padding:6px 0 0;font-size:0;line-height:0;">
                <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;"><tr>
                  <td valign="bottom" style="font-size:0;line-height:0;">{img('h-cta2-plane.jpg',243,'',243,'margin:0;border-radius:0 0 0 20px;')}</td>
                  <td width="184" valign="top" align="center" style="width:184px;min-width:184px;font-size:0;line-height:0;">{link(HOME,img('h-cta-btn.png',184,'Explore TRVLER.CO',184),'Explore TRVLER.CO')}</td>
                  <td valign="bottom" style="font-size:0;line-height:0;">{img('h-cta2-stripes.jpg',243,'',243,'margin:0 0 0 auto;border-radius:0 0 20px 0;')}</td>
                </tr></table>
              </td></tr>
            </table>''','30px 0 0'))
icons=[('i-s1.png','Facebook','https://www.facebook.com/trvler.co'),('i-s2.png','Instagram','https://www.instagram.com/trvler.co/'),
       ('i-s3.png','TikTok','https://www.tiktok.com/@trvler.co'),('i-s4.png','YouTube','https://www.youtube.com/@trvler-co'),
       ('i-s5.png','X','https://x.com/Trvler_co'),('i-s6.png','Pinterest','https://ca.pinterest.com/trvlerco/')]
ic=''.join(f'<td style="padding:0 9px;font-size:0;line-height:0;">{link(u,img(s,36,a,36,"margin:0;"),a)}</td>' for s,a,u in icons)
P.append(row(f'''            <p style="margin:0;font-family:{JAK};font-size:15px;line-height:22px;font-weight:600;color:#003D6F;text-align:center;">Got This From A Friend? Lucky Them, And Now Lucky You.<br>Subscribe To The {link(MAG,'<span style="color:#FF2E93;">TRVLER.Co Magazine &rarr;</span>')}</p>
            <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:18px auto 0;border-collapse:collapse;"><tr>{ic}</tr></table>''','41px 0 0'))
legal=f'''            <p style="margin:0;font-family:Arial,Helvetica,sans-serif;font-size:13px;line-height:20px;color:#6B7280;text-align:center;">You&rsquo;re receiving this email because you subscribed to The Trvler.co Magazine or requested updates from {link(HOME,'<span style="color:#6B7280;text-decoration:underline;">Trvler.co</span>')}. Travel information may change, so please confirm important details with the relevant official provider before making plans.</p>
            <p style="margin:12px 0 0;font-family:Arial,Helvetica,sans-serif;font-size:13px;line-height:20px;text-align:center;">{link(t('https://trvler.co/privacy-policy'),'<span style="color:#003D6F;text-decoration:underline;">Privacy Policy</span>')}&nbsp;&nbsp;&bull;&nbsp;&nbsp;{link(t('https://trvler.co/terms-and-conditions'),'<span style="color:#003D6F;text-decoration:underline;">Terms of Use</span>')}&nbsp;&nbsp;&bull;&nbsp;&nbsp;{link(t('https://trvler.co/contact'),'<span style="color:#003D6F;text-decoration:underline;">Contact Us</span>')}</p>'''
P.append(row(legal,'32px 0 32px'))

html=f'''<!doctype html>
<html lang="en" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="x-apple-disable-message-reformatting">
<meta name="color-scheme" content="light">
<meta name="supported-color-schemes" content="light">
<title>The Trvler.co Magazine - Issue 02</title>
<!--[if mso]><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml><![endif]-->
<style>
  img{{-ms-interpolation-mode:bicubic}}
  a{{text-decoration:none}}
  /* Layout works WITHOUT this block (beehiiv / some Gmail apps drop it): the two halves of each
     card are inline-block divs that wrap by themselves on narrow screens. This only lets them
     fill the full phone width when the client keeps the style. */
  @media only screen and (max-width:719px){{
    .col{{max-width:100%!important;width:100%!important}}
    .col img{{max-width:100%!important;width:100%!important}}
    .gut{{padding-left:12px!important;padding-right:12px!important}}
    .mhide{{display:none!important;max-height:0!important;overflow:hidden!important}}
  }}
</style>
<style>body{{margin:0;padding:0;background:#FFFFFF}}</style>
</head>
<body style="margin:0;padding:0;background:#FFFFFF;">
  <div style="display:none;max-height:0;overflow:hidden;opacity:0;mso-hide:all;">From Toronto to Texas to Dubai, you&rsquo;ve read, shared and packed your bags with us.&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;border-collapse:collapse;background:#FFFFFF;">
{''.join(P)}  </table>
</body>
</html>
'''
open(OUT+'/index.html','w').write(html)
print(len(html.encode()))
