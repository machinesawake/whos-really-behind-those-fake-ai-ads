# Draws the case board. Run from this folder after ../get_fonts.py; writes board.html (then ../render.py makes the picture).
import base64,math
B=lambda n:base64.b64encode(open(n,'rb').read()).decode()
W,H=1920,1080; out=[];strings=[];P={}
def card(k,x,y,w,h,rot,body,bg='#efe4c8',cls=''):
    P[k]=(x+w/2,y+12)
    out.append(f'<div class="c {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);transform-origin:50% 12px;background-color:{bg}">{body}</div>')
def photo(k,x,y,w,h,rot,img,cap,extra='',pos='50% 30%'):
    card(k,x,y,w,h,rot,f'<div class="ph" style="background:url(data:image/jpeg;base64,{B(f"photos/{img}.jpg")}) {pos}/cover">{extra}</div><div class="cap">{cap}</div>','#f4efe2','pol')
def st(k,x,y,w,h,r,t,bg='#f6d75e',c=''): card(k,x,y,w,h,r,f'<div class="hw {c}">{t}</div>',bg,'st')
Q='<div class="q">?</div>'
out.append('<div class="c head" style="left:590px;top:26px;width:740px;height:96px;transform:rotate(-.6deg)">WHO’S BEHIND THE FAKE AI ADS?</div>')
photo('george',50,140,262,300,-3,'george','“George”, capmaker')
st('gn',56,452,250,92,2,'His photo’s file name is from an AI tool')
photo('cust',56,575,240,290,2.5,'cust','His “customer”')
st('cn',70,882,214,66,-2,'Shirt is gibberish')
card('fcnl',350,170,250,148,1.5,'<b>FCNL Services LLC</b><br>Sheridan, Wyoming<br><i>Named by both shops</i>')
card('had',350,372,250,120,-1.5,'<b>Hadley’s House</b><br>Home goods shop')
photo('who1',360,540,226,250,-2,'who','Owner not found',Q)
photo('crab',650,150,320,350,-1.5,'crab','The canned crab ad')
photo('mob',1005,150,220,262,3,'tuna','Label: “Solid tuna”',pos='50% 100%')
card('mir',640,545,310,196,1.5,'<b>Who paid, says Meta</b><br>TecDo Hong Kong<br>MeetSocial, Shanghai<br>GIMC, Hong Kong<br><i>Ad agencies, for near-identical crab ads</i>')
photo('who2',690,770,200,204,-2,'who','Their client?',Q)
card('tool',985,460,268,196,-1.5,'<b>toolnst.com</b><br>A separate shop. About 350 ads in Meta’s library, under at least 18 page names.')
card('pay',985,700,262,128,1.5,'<b>Hong Kong Xinwang</b><br>Takes PayPal for toolnst')
card('king',1330,160,300,150,2,'<b>Blackburn, UK</b><br>Registered address of Abundance, a company toolnst names')
st('kn',1345,345,270,90,-1.5,'4 companies set up here within days')
card('four',1330,475,300,178,-1.5,'<b>Four matching names</b><br>Abundance, Fortune, Prosperity, Blessing<br><i>Digital Technology Ltd</i>')
card('shops',1330,695,300,130,1.5,'<b>More than a dozen shops</b><br>list one of the four')
card('jih',1652,160,240,180,-1.5,'<b>Xiamen Jihong</b><br>Its subsidiary’s name is on some of these shops')
st('not',1665,365,216,150,-2,'LINKED, NOT PROVEN. A name in the small print is a clue','#f7c9a8','red')
card('meta',985,862,560,104,-.6,'<b class="big">META</b> carried ads for George, the canned crab and toolnst','#dfe6e4')
def s(a,b,solid=True): strings.append((P[a],P[b],solid))
s('george','fcnl');s('had','fcnl');s('fcnl','who1',False);s('george','cust')
s('crab','mob');s('crab','mir');s('mir','who2',False)
s('tool','pay');s('tool','king');s('king','four');s('four','shops');s('shops','jih',False)
s('meta','tool');s('meta','mir');s('meta','cust')
def path(a,b): d=math.dist(a,b); return f'M{a[0]} {a[1]} Q{(a[0]+b[0])/2} {(a[1]+b[1])/2+d*.05} {b[0]} {b[1]}'
sv=''
for a,b,sol in strings:
    p=path(a,b); da='' if sol else 'stroke-dasharray="15 10"'
    sv+=f'<path d="{p}" transform="translate(4 8)" stroke="#000" opacity=".4" stroke-width="5" fill="none" {da}/><path d="{p}" stroke="#b8221a" stroke-width="4.5" fill="none" {da}/><path d="{p}" stroke="#ff7a5c" stroke-width="1.2" fill="none" {da} opacity=".8"/>'
pn=''.join(f'<ellipse cx="{x+6}" cy="{y+10}" rx="10" ry="6" opacity=".45"/><circle cx="{x}" cy="{y}" r="10" fill="url(#pg)"/>' for x,y in P.values())
key='<div class="c key" style="left:56px;top:990px;width:1130px;height:56px"><svg width="80" height="12"><path d="M0 6H80" stroke="#b8221a" stroke-width="5"/></svg> on the shops’ own pages, filings or Meta’s ad library <svg width="80" height="12"><path d="M0 6H80" stroke="#b8221a" stroke-width="5" stroke-dasharray="14 9"/></svg> reported, or not settled</div>'
open('board.html','w',encoding='utf-8').write(f'''<meta charset=utf8><style>
@font-face{{font-family:PM;src:url(data:font/ttf;base64,{B("../fonts/Permane.ttf")})}}@font-face{{font-family:SE;src:url(data:font/ttf;base64,{B("../fonts/Special.ttf")})}}@font-face{{font-family:CV;src:url(data:font/ttf;base64,{B("../fonts/Caveat.ttf")})}}
*{{box-sizing:border-box}}body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;position:relative;background:#7a5230}}
.cork,.light,.str{{position:absolute;inset:0}}
.light{{background:radial-gradient(ellipse 1200px 800px at 48% 30%,rgba(255,196,110,.30),rgba(255,150,50,.12) 50%,rgba(8,40,52,.72) 100%);mix-blend-mode:multiply;pointer-events:none}}
.glow{{position:absolute;inset:0;background:radial-gradient(ellipse 760px 420px at 48% 6%,rgba(255,170,70,.28),transparent 100%);mix-blend-mode:screen}}
.frame{{position:absolute;inset:0;border:16px solid #16323a;box-shadow:inset 0 0 60px #000c}}
.c{{position:absolute;padding:28px 14px 8px;font:20px/1.27 SE;color:#1b1b1b;box-shadow:3px 8px 14px #0009;background-image:linear-gradient(135deg,#fff3 0,#0000 40%,#0002 100%)}}
.c b{{font-size:21px}}.c i{{font-style:normal;color:#51483a}}.c .big{{font-size:28px}}
.pol{{padding:11px 11px 0}}.ph{{height:calc(100% - 46px);position:relative;box-shadow:inset 0 0 22px #0007;filter:contrast(.95) saturate(.88) sepia(.12)}}.cap{{font:700 24px/46px CV;text-align:center;white-space:nowrap}}
.q{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:84px PM;color:#d8402a}}
.hw{{font:700 25px/1.05 CV}}.red{{color:#9c1c10}}.st{{padding:26px 10px 6px;text-align:center}}
.head{{background-color:#f4ecd6;font:41px/96px PM;padding:0;text-align:center;color:#a81d12;white-space:nowrap}}
.key{{background-color:#efe4c8;padding:0 18px;font-size:19px;line-height:56px;white-space:nowrap}}.key svg{{vertical-align:middle;margin:0 8px}}
</style><svg class=cork width={W} height={H}><defs><radialGradient id=pg cx=.35 cy=.3><stop offset=0 stop-color="#ffb09c"/><stop offset=.35 stop-color="#d8331f"/><stop offset=1 stop-color="#7d150c"/></radialGradient></defs>
<filter id=n><feTurbulence type=fractalNoise baseFrequency=".09 .11" numOctaves=5 seed=4 /><feColorMatrix values="0 0 0 0 .2  0 0 0 0 .1  0 0 0 0 .04  0 0 0 4 -1.9"/></filter><filter id=m><feTurbulence type=fractalNoise baseFrequency=".16" numOctaves=4 seed=11 /><feColorMatrix values="0 0 0 0 .86  0 0 0 0 .62  0 0 0 0 .36  0 0 0 4 -2.2"/></filter>
<rect width=100% height=100% fill="#a8743f"/><rect width=100% height=100% filter=url(#m) opacity=.55 /><rect width=100% height=100% filter=url(#n) opacity=.7 /></svg>
<svg class=str width={W} height={H}>{sv}</svg>{"".join(out)}{key}<svg class=str width={W} height={H}>{pn}</svg><div class=light></div><div class=glow></div><div class=frame></div>''')
