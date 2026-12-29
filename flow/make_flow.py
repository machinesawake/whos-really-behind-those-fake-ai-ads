# Draws the animated "how a fake AI ad gets to you" page. Run from this folder after ../get_fonts.py; writes flow.html.
import base64
B=lambda n:base64.b64encode(open(n,'rb').read()).decode()
J=lambda n:f"data:image/jpeg;base64,{B('../board/photos/'+n+'.jpg')}"
S=[("MAKE IT","An AI tool makes the shopkeeper",f'<img src="{J("george")}"><div class="file">hf_20260222_084442….jpg</div>',"His own site still has the file name"),
("HIDE IT","A page nobody knows runs the ad",'<div class="pg"><div class="av"></div><b>Frutichi Freracktor</b><span>8 followers</span></div>',"The page behind one canned crab ad"),
("PAY FOR IT","An ad agency’s name is on the bill",f'<div class="pay"><small>PAYER</small><b>TECDO HONG KONG LIMITED</b><small>PAYER</small><b>MEETSOCIAL, SHANGHAI</b><small>PAYER</small><b>GIMC, HONG KONG</b></div>',"Three agencies, near-identical crab ads"),
("AIM IT","Meta puts it in front of people",'<div class="dots">'+''.join(f'<i class="{"o" if k<8 else ""}"></i>' for k in range(10))+'</div><div class="dl">8 in 10 were 55 or older</div>',"Who saw one crab ad in the UK"),
("SELL IT","The same ad leads to different shops",f'<img src="{J("tuna")}" style="object-position:50% 100%">',"livoranza · zonebazaar · finasx"),
("COLLECT","A company you’ve never heard of",'<div class="pp"><div class="coin">$</div><b>Hong Kong Xinwang</b><span>takes PayPal for toolnst</span></div>',"Named in the shop’s small print")]
X=lambda i:44+i*308
cards=''.join(f'<div class="cd" id="c{i}" style="left:{X(i)}px"><div class="n">{i+1}</div><h2>{a}</h2><div class="im">{h}</div><p>{b}</p><em>{e}</em></div>' for i,(a,b,h,e) in enumerate(S))
open('flow.html','w',encoding='utf-8').write(f'''<meta charset=utf8><style>
@font-face{{font-family:PM;src:url(data:font/ttf;base64,{B("../fonts/Permane.ttf")})}}@font-face{{font-family:SE;src:url(data:font/ttf;base64,{B("../fonts/Special.ttf")})}}
*{{box-sizing:border-box;margin:0}}body{{width:1920px;height:1080px;overflow:hidden;background:#06222b;position:relative;color:#f4ead0;font-family:SE}}
#bg{{position:absolute;inset:-60px;background:radial-gradient(ellipse 900px 520px at var(--gx,20%) 42%,rgba(255,160,60,.34),transparent 70%),radial-gradient(ellipse 1500px 700px at 50% 110%,#0d4350,transparent 70%)}}
h1{{position:absolute;left:0;right:0;top:34px;text-align:center;font:46px PM;color:#ffb84d}}
.cd{{position:absolute;top:318px;width:290px;height:410px;background:#efe4c8;color:#17252a;padding:16px;box-shadow:0 14px 30px #000a}}
.cd h2{{font:25px PM;color:#a81d12;margin:0 0 10px 46px;line-height:34px;white-space:nowrap}}.n{{position:absolute;left:12px;top:12px;width:42px;height:42px;border-radius:50%;background:#e8871e;color:#fff;font:25px/42px PM;text-align:center}}
.im{{height:208px;background:#0c313b;position:relative;overflow:hidden}}.im img{{width:100%;height:100%;object-fit:cover;object-position:50% 20%}}
.cd p{{font-size:22px;line-height:1.15;margin-top:12px}}.cd em{{position:absolute;left:16px;right:10px;bottom:12px;font-style:normal;font-size:16.5px;color:#6a4b28}}
.file{{position:absolute;left:8px;right:8px;bottom:8px;background:#06222bee;color:#ffc864;font:16px/30px monospace;text-align:center}}
.pg,.pp{{height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:9px;color:#f4ead0}}.pg b,.pp b{{font-size:22px}}.pg span,.pp span{{font-size:19px;color:#ffc864}}
.av{{width:78px;height:78px;border-radius:50%;background:radial-gradient(circle at 50% 38%,#8aa3a6 0 17px,transparent 18px),radial-gradient(circle at 50% 105%,#8aa3a6 0 34px,transparent 35px),#294e58}}
.pay{{padding:10px 14px;color:#f4ead0}}.pay small{{display:block;color:#ffc864;font-size:14px;margin-top:7px}}.pay b{{font-size:17.5px;white-space:nowrap}}
.dots{{display:grid;grid-template-columns:repeat(5,38px);gap:12px 12px;justify-content:center;padding-top:34px}}.dots i{{width:38px;height:52px;background:radial-gradient(circle at 50% 13px,#4c6e76 0 11px,transparent 12px),radial-gradient(ellipse 18px 24px at 50% 52px,#4c6e76 98%,transparent)}}.dots i.o{{background:radial-gradient(circle at 50% 13px,#ffb347 0 11px,transparent 12px),radial-gradient(ellipse 18px 24px at 50% 52px,#ffb347 98%,transparent)}}.dl{{text-align:center;color:#ffc864;font-size:19px;margin-top:12px}}
.coin{{width:74px;height:74px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffe39a,#e8971e);color:#7a4300;font:42px/74px PM;text-align:center}}
svg{{position:absolute;inset:0}}
#who{{position:absolute;left:810px;top:104px;width:300px;height:150px;text-align:center}}#who .h{{width:104px;height:104px;margin:0 auto;border-radius:50%;background:radial-gradient(circle at 50% 38%,#02090c 0 26px,transparent 27px),radial-gradient(circle at 50% 112%,#02090c 0 48px,transparent 49px),#17505e;border:3px solid #d8402a;font:52px/100px PM;color:#ff5a3c}}#who span{{display:block;margin-top:6px;font-size:22px;color:#ffb84d}}
.b{{position:absolute;font-size:31px;line-height:1.3;left:0;right:0;text-align:center}}#m1{{top:878px}}#m2{{top:940px}}
.b strong{{color:#ffb84d;font-weight:400}}#ft{{position:absolute;left:0;right:0;bottom:22px;text-align:center;font-size:17px;color:#9db6b8}}
</style><div id=bg></div><h1>HOW A FAKE AI AD GETS TO YOU</h1>
<svg width=1920 height=1080 id=sv></svg><div id=who><div class=h>?</div><span>The one we can’t see</span></div>{cards}
<svg width=1920 height=1080 id=co></svg>
<div class=b id=m1>Page taken down? <strong>The same ad runs from another page.</strong></div><div class=b id=m2><strong>Meta is paid for the ad,</strong> whether or not you’re happy with the parcel.</div>
<div id=ft>The steps come from different cases we looked at. No single ad shows all six.</div>
<script>
const X=i=>44+i*308+145,cl=(v)=>Math.max(0,Math.min(1,v)),e=v=>1-Math.pow(1-cl(v),3),q=s=>document.querySelector(s);
const T0=.6,ST=2.1;
function pq(p,k){{const [a,b,c]=p,u=1-k;return [u*u*a[0]+2*u*k*b[0]+k*k*c[0],u*u*a[1]+2*u*k*b[1]+k*k*c[1]]}}
function seg(p,f,col,w,dash){{let d='';const n=Math.max(1,Math.round(50*f));for(let i=0;i<=n;i++){{const z=pq(p,f*i/n);d+=(i?'L':'M')+z[0]+' '+z[1]}}return f<=0?'':`<path d="${{d}}" fill="none" stroke="${{col}}" stroke-width="${{w}}" stroke-linecap="round" ${{dash?'stroke-dasharray="14 12"':''}}/>`}}
function seek(t){{let s='',c='';
 const act=cl((t-T0)/(ST*6))*5.2;q('#bg').style.setProperty('--gx',(8+act*17)+'%');
 for(let i=0;i<6;i++){{const a=T0+i*ST,k=e((t-a)/.6),el=q('#c'+i);const bob=Math.sin(t*1.3+i)*3;el.style.opacity=k;el.style.transform=`translateY(${{(1-k)*70+bob}}px) rotate(${{(1-k)*5+Math.sin(t*.8+i*2)*.35}}deg) scale(${{1+.05*Math.exp(-Math.pow((t-a-.9)/.7,2))}})`;}}
 document.querySelectorAll('.dots i').forEach((x,j)=>x.style.opacity=e((t-T0-3*ST-.5-j*.09)/.3));
 // step line
 for(let i=0;i<5;i++) s+=seg([[X(i)+100,300],[X(i)+154,272],[X(i+1)-100,300]],cl((t-T0-(i+1)*ST+.5)/.6),'#ffb347',4);
 // hidden client
 const W=T0+6*ST+.2;q('#who').style.opacity=e((t-W)/.7);
 for(const [i,h] of [[0,170],[2,215],[5,170]]) s+=seg(i==2?[[892,160],[800,195],[X(i)-20,316]]:[[960+(i<3?-70:70),i<3?140:160],[(960+X(i))/2,h-20],[X(i),318]],cl((t-W-.5)/.9),'#d8402a',4,1);
 // loop back
 const L=W+2;const lp=[[X(5)-80,742],[ (X(5)+X(1))/2,950],[X(1),742]];s+=seg(lp,cl((t-L)/1.1),'#d8402a',5);
 if(t>L+1.1){{s+=`<path d="M${{X(1)-4}} 736l28 10l-14 18z" fill="#d8402a"/>`;const z=pq(lp,((t-L)*.35)%1);c+=`<g transform="translate(${{z[0]}} ${{z[1]}}) rotate(${{Math.sin(t*3)*8}})"><rect x="-24" y="-16" width="48" height="32" rx="3" fill="#efe4c8" stroke="#a81d12" stroke-width="3"/><path d="M-14 -4H14M-14 5H6" stroke="#a81d12" stroke-width="3"/></g>`}}
 q('#m1').style.opacity=e((t-L-.4)/.6);
 const M=L+2;q('#m2').style.opacity=e((t-M)/.6);
 if(t>M) for(let j=0;j<7;j++){{const k=((t-M)*.42+j/7)%1;if((t-M)*.42<j/7*1)continue;const z=pq([[X(2)+40,300],[(X(2)+X(3))/2,225],[X(3)-10,312]],k);c+=`<g opacity="${{Math.sin(k*3.14)}}" transform="translate(${{z[0]}} ${{z[1]}})"><circle r="15" fill="#ffc23d" stroke="#a86400" stroke-width="3"/><text y="7" text-anchor="middle" font-size="20" fill="#7a4300" font-family="PM">$</text></g>`}}
 q('#ft').style.opacity=e((t-M-1)/.6);
 q('#sv').innerHTML=s;q('#co').innerHTML=c;}}
seek(+(location.hash.slice(1)||22));</script>''')
