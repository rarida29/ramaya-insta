import json,sys,os,subprocess,html
CSS='''@font-face{font-family:M;src:url(marcellus.woff2)}
@font-face{font-family:U;src:url(mulish-400.woff2);font-weight:400}
@font-face{font-family:U;src:url(mulish-600.woff2);font-weight:600}
@font-face{font-family:U;src:url(mulish-700.woff2);font-weight:700}
*{box-sizing:border-box;margin:0;padding:0}
body{width:%(W)dpx;height:%(H)dpx;background:#F7F3E2;font-family:U;color:#1D2E33;position:relative;overflow:hidden}
.k{font-weight:700;letter-spacing:4px;font-size:26px;text-transform:uppercase;color:#A64A34}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(29,46,51,.15) 0%%,rgba(29,46,51,.05) 35%%,rgba(29,46,51,.78) 100%%)}
.cov{position:absolute;left:90px;right:90px;bottom:%(CB)dpx;color:#fff}
.cov .k{color:#F2D3C4;margin-bottom:26px}
.cov h1{font-family:M;font-weight:400;font-size:%(CF)dpx;line-height:1.08}
.cov p{font-weight:700;font-size:34px;margin-top:30px}
.lg{position:absolute;top:70px;left:70px;width:130px;height:130px;border-radius:50%%;background:#F7F3E2 url(logo.png) center/88%% no-repeat}
.lgs{position:absolute;top:90px;right:90px;width:105px;height:105px;background:url(logo.png) center/contain no-repeat}
.tx{position:absolute;left:90px;right:90px;top:230px;bottom:150px;display:flex;flex-direction:column;justify-content:center}
.ph .tx{display:block;bottom:auto}
.tx h2{font-family:M;font-weight:400;font-size:84px;line-height:1.12;margin:34px 0 32px}
.tx p{font-size:39px;line-height:1.5;color:#4A5559;margin-bottom:22px}
.tx ul{list-style:none}.tx li{font-size:39px;line-height:1.4;margin-bottom:24px;padding-left:52px;position:relative}
.tx li:before{content:"✓";position:absolute;left:0;color:#1B626E;font-weight:700}
.tx .em{color:#1B626E;font-weight:700}
.ft{position:absolute;left:90px;right:90px;bottom:70px;display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:26px;color:#4A5559}
.dots span{display:inline-block;width:12px;height:12px;border-radius:50%%;background:#E8DFC8;margin-left:8px}.dots span.on{background:#1B626E}
.cta{background:#1B626E;color:#F7F3E2}.cta .k{color:#F2D3C4}.cta .tx p{color:#F7F3E2}.cta .ft{color:#F2D3C4}.cta .tx .em{color:#fff}.cta .lgs{background:#F7F3E2 url(logo.png) center/86%% no-repeat;border-radius:50%%;width:120px;height:120px}.cta .dots span{background:rgba(247,243,226,.3)}.cta .dots span.on{background:#F7F3E2}
.box{background:rgba(255,255,255,.1);border:2px solid rgba(247,243,226,.35);border-radius:28px;padding:34px 40px;margin:10px 0 34px}
.box b{font-family:M;font-weight:400;font-size:52px;display:block;color:#fff}.box span{font-size:30px;display:block;margin-top:10px}
.half{position:absolute;left:0;right:0;top:0;height:%(PH)dpx;background-size:cover;background-position:center}
'''
EXTRA=''
def page(sl,i,n,W,H):
    t=sl['type'];dots='<span class="dots">'+''.join('<span class="on"></span>' if j==i else '<span></span>' for j in range(n))+'</span>'
    ft=f'<div class="ft"><span>@ramaya_voyages</span>{dots}</div>'
    if t=='cover':
        b=f'<div class="bg" style="background-image:url({sl["img"]});background-position:{sl.get("pos","center")}"></div><div class="sh"></div><div class="lg"></div><div class="cov"><div class="k">{sl["k"]}</div><h1>{sl["h"]}</h1>'+(f'<p>{sl["p"]}</p>' if sl.get('p') else '')+'</div>'
        cls=''
    elif t=='photo':
        b=f'<div class="half" style="background-image:url({sl["img"]});background-position:{sl.get("pos","center")}"></div><div class="tx" style="top:{sl.get("top",660)}px"><div class="k">{sl["k"]}</div><h2 style="margin-bottom:22px">{sl["h"]}</h2>'+''.join(f'<p>{x}</p>' for x in sl.get('ps',[]))+'</div>'+ft;cls='ph'
    else:
        inner=''.join(f'<p>{x}</p>' for x in sl.get('ps',[]))
        if sl.get('li'): inner+='<ul>'+''.join(f'<li>{x}</li>' for x in sl['li'])+'</ul>'
        if sl.get('box'): inner=f'<div class="box"><b>{sl["box"][0]}</b>'+''.join(f'<span>{x}</span>' for x in sl['box'][1:])+'</div>'+inner
        inner+=''.join(f'<p>{x}</p>' for x in sl.get('after',[]))
        b=f'<div class="lgs"></div><div class="tx"><div class="k">{sl["k"]}</div><h2>{sl["h"]}</h2>{inner}</div>'+ft
        cls='cta' if t=='cta' else ''
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS%dict(W=W,H=H,CB=sl.get("cb",150),CF=sl.get("cf",88),TT=sl.get("tt",250),PH=sl.get("ph",600))}{EXTRA}</style></head><body class="{cls}">{b}</body></html>'
spec=json.load(open(sys.argv[1]));EXTRA=spec.get('css','');W,H=spec.get('size',[1080,1350]);out=spec['out'];os.makedirs(out,exist_ok=True)
n=len(spec['slides'])
for i,sl in enumerate(spec['slides']):
    open(f'_s{i}.html','w').write(page(sl,i,n,W,H))
    subprocess.run(['node','shot2.js',os.path.abspath(f'_s{i}.html'),f'{out}/s{i+1:02d}.jpg',str(W),str(H)],check=True)
print('ok',n)
