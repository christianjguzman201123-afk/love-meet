# Builds the website (../index.html and ../icon-*.png) from page.html and ../img. Needs Pillow.
import math,os
from PIL import Image,ImageChops,ImageDraw
H=os.path.dirname(os.path.abspath(__file__));O=os.path.join(H,'..')
s=open(H+'/page.html').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
r('content="width=device-width,initial-scale=1">','''content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="A fan-made mobile remake of the parody dating site from Grand Theft Auto IV. Every match is a game character.">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icon-180.png">
<link rel="icon" type="image/png" href="icon-192.png">
<meta name="theme-color" content="#a93a86">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Love Meet">
<meta name="apple-mobile-web-app-status-bar-style" content="default">''')
r('</style></head>','#hd{height:calc(88px + env(safe-area-inset-top));padding-top:env(safe-area-inset-top);background-position:0 env(safe-area-inset-top)}#hd.th{height:calc(66px + env(safe-area-inset-top));padding-top:env(safe-area-inset-top)}#toast{top:calc(98px + env(safe-area-inset-top))}.ov{padding-top:calc(24px + env(safe-area-inset-top));padding-bottom:calc(24px + env(safe-area-inset-bottom))}</style></head>')
r('}</script></body>',"if('serviceWorker'in navigator)navigator.serviceWorker.register('sw.js').catch(()=>{});\n}</script></body>")
open(O+'/index.html','w').write(s)
# icon: the logo cut out of the banner by colour, over a white heart
Z=1024;bn=Image.open(O+'/img/banner.jpg').convert('RGB').crop((62,1,346,112));top,bot=(196,88,156),(118,28,88)
bn=bn.resize((bn.width*4,bn.height*4),Image.LANCZOS)
def ramp(a,b):return lambda v:max(0,min(255,round((v-a)*255/(b-a))))
R,G,B=bn.split();al=ImageChops.multiply(R.point(ramp(196,222)),ImageChops.multiply(B.point(ramp(160,186)),G.point(ramp(92,122))))
def draw(k):
    ic=Image.new('RGB',(Z,Z));d=ImageDraw.Draw(ic)
    for y in range(Z):d.line((0,y,Z,y),fill=tuple(round(a+(b-a)*y/Z) for a,b in zip(top,bot)))
    w=round(Z*.9*k);h=round(bn.height*w/bn.width);ic.paste(bn.resize((w,h),Image.LANCZOS),((Z-w)//2,round(Z/2-Z*.33*k)),al.resize((w,h),Image.LANCZOS))
    q=13*k;d.polygon([(Z/2+q*16*math.sin(t/60)**3,Z/2+Z*.2*k-q*(13*math.cos(t/60)-5*math.cos(t/30)-2*math.cos(t/20)-math.cos(t/15))) for t in range(377)],fill='#fff')
    return ic
def out(im,n,z):im.resize((z,z),Image.LANCZOS).save(f'{O}/icon-{n}.png',optimize=True)
a=draw(1);out(a,'180',180);out(a,'192',192);out(a,'512',512);out(draw(.78),'maskable-512',512)
