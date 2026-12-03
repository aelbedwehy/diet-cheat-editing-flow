import json,os,urllib.parse,html
P=os.getcwd()
mkv=[f for f in os.listdir('.') if f.endswith('.mkv')][0]
SRC=urllib.parse.quote(mkv)
words=json.load(open([f for f in os.listdir('.') if f.endswith('transcript.json')][0]))['words']
# (id, kind, timeline start, duration, media start, object-position | crops)
TOP=(80,140,900); BOT=(800,40,1080)
# cold open on camera (Abdullah: never open on the illustrations); start times are cumulative
_seq=[("f","split",3.36,388.74,1300),("b1","ill",8.613,75.3,"70% 50%"),("b2","split",6.687,83.913,960),("c","ill",6.1,118.4,"95% 50%"),
      ("d","split",6.0,199.5,1210),("e","split",6.45,211.3,1210),("g1","split",5.82,430.72,1320),("g2","ill",6.66,436.54,"60% 50%"),
      ("h","split",8.35,483.3,1616),("i1","split",3.48,491.7,1616),("i2","ill",1.7,498.0,"55% 50%"),("j","split",5.8,423.7,1180),("k","split",2.1,572.2,1290)]
cuts=[];_t=0.0
for cid,kind,du,ms,ex in _seq:
    cuts.append((cid,kind,round(_t,3),du,ms,ex)); _t+=du
VEND=round(cuts[-1][2]+cuts[-1][3],3); END=round(VEND+1.58,3)
def r(x): return f"{x:.3f}".rstrip('0').rstrip('.')
def panel_style(c):
    x,y,w=c; s=1080/w
    return f"position:absolute;width:{r(1920*s)}px;height:{r(1080*s)}px;left:{r(-x*s)}px;top:{r(-y*s)}px"
vids=[]
for cid,kind,st,du,ms,extra in cuts:
    common=f'src="{SRC}" playsinline data-start="{r(st)}" data-duration="{r(du)}" data-media-start="{r(ms)}" data-track-index="0"'
    if kind=="ill":
        vids.append(f'      <video id="v-{cid}" class="clip" {common} data-has-audio="true" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{extra}"></video>')
    else:
        x=max(0,min(1920-607.5,extra-303.75)); sc=1920/1080
        vids.append(f'      <video id="v-{cid}" class="clip" {common} data-has-audio="true" style="position:absolute;top:0;height:1920px;width:{r(1920*sc)}px;left:{r(-x*sc)}px"></video>')
# ---------- captions ----------
tw=[]
for cid,kind,st,du,ms,_ in cuts:
    for w in words:
        if ms<=w['start']<ms+du-0.05:
            tw.append(dict(t=w['text'].strip(' .،,؟?!'),s=st+w['start']-ms,e=min(st+w['end']-ms,st+du),cut=cid))
tw=[w for w in tw if w['t']]
groups=[];i=0
while i<len(tw):
    w=tw[i]; g=[w]
    if i+1<len(tw):
        n=tw[i+1]
        if n['cut']==w['cut'] and n['s']-w['e']<0.15 and len(w['t'])+len(n['t'])<=11 and n['e']-w['s']<0.75: g.append(n)
    groups.append(g); i+=len(g)
HIT0,HIT1=60.568,61.52
HIDE=[(2.05,24.84),(26.16,30.84),(43.03,49.78),(HIT0,HIT1),(69.02,END)]
caps=[]
for k,g in enumerate(groups):
    s=g[0]['s']; e=g[-1]['e']
    nxt=groups[k+1][0]['s'] if k+1<len(groups) else END
    end=nxt if nxt-e<0.3 else e+0.12
    end=min(end,END)
    if end-s<0.2: end=min(s+0.2,nxt) if nxt>s+0.2 else end
    skip=False
    for h0,h1 in HIDE:
        if s<h1 and end>h0:
            if s>=h0: skip=True
            else: end=min(end,h0)
    if skip or end-s<0.2: continue
    caps.append((s,end," ".join(x['t'] for x in g)))
cap_html="\n".join(f'    <div id="cg-{k}" class="ap-cap ap-cap--vertical cg"><span>{html.escape(t)}</span></div>' for k,(s,e,t) in enumerate(caps))
cap_js="\n".join(f'    tl.set("#cg-{k}",{{opacity:1}},{r(s)}); tl.set("#cg-{k}",{{opacity:0}},{r(e)});' for k,(s,e,t) in enumerate(caps))
open("compositions/captions.html","w").write(f'''<template>
  <link rel="stylesheet" href="assets/adham.css" />
  <style>
    #root {{ position: absolute; inset: 0; overflow: visible; --cap-top: 1290px; }}
    .cg {{ opacity: 0; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="1080" data-height="1920" data-layout-allow-overflow>
{cap_html}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{cap_js}
    tl.set({{}}, {{}}, {r(END)});
    window.__timelines["captions"] = tl;
  </script>
</template>
''')
gl=[]
open("index.html","w").write(f'''<!doctype html>
<html lang="ar">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <link rel="stylesheet" href="assets/adham.css" />
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #bg {{ position: absolute; inset: 0; background: #000; }}
      #stage {{ position: absolute; inset: 0; overflow: hidden; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{r(END)}" data-width="1080" data-height="1920">
      <div id="bg"></div>
      <div id="stage">
{chr(10).join(vids)}
      </div>
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" class="clip" data-start="0" data-duration="{r(END)}" data-track-index="2" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index:4"></div>
      <div id="montage" data-composition-id="montage" data-composition-src="compositions/montage.html" class="clip" data-start="5.71" data-duration="7.5" data-track-index="7" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:3"></div>
      <div id="tip" data-composition-id="tip" data-composition-src="compositions/tip.html" class="clip" data-start="3.36" data-duration="15.3" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:5"></div>
      <div id="clock" data-composition-id="clock" data-composition-src="compositions/clock.html" class="clip" data-start="18.66" data-duration="6.1" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:5"></div>
      <div id="ratio" data-composition-id="ratio" data-composition-src="compositions/ratio.html" class="clip" data-start="24.76" data-duration="6.0" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:5"></div>
      <div id="funnel" data-composition-id="funnel" data-composition-src="compositions/funnel.html" class="clip" data-start="43.03" data-duration="6.66" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:5"></div>
      <div id="payoff" data-composition-id="payoff" data-composition-src="compositions/payoff.html" class="clip" data-start="69.02" data-duration="3.73" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:5"></div>
      <audio id="sfx-radio" class="clip" src="assets/FM Radio Static.mp3" data-start="3.26" data-duration="1.4" data-media-start="0" data-volume="0.35" data-track-index="6" data-fade-out="0.4"></audio>
      <audio id="sfx-whoosh-convoy" class="clip" src="assets/Deep Whoosh 1.mp3" data-start="5.26" data-duration="1.5" data-media-start="0" data-volume="0.45" data-track-index="5"></audio>
      <audio id="sfx-whoosh-clock" class="clip" src="assets/Deep Whoosh 1.mp3" data-start="18.21" data-duration="1.5" data-media-start="0" data-volume="0.6" data-track-index="4"></audio>
      <audio id="sfx-tick" class="clip" src="assets/Clock ticking.mp3" data-start="19.06" data-duration="5.6" data-media-start="0" data-volume="0.5" data-track-index="5" data-fade-out="0.4"></audio>
      <audio id="sfx-whoosh-ratio" class="clip" src="assets/Deep Whoosh 1.mp3" data-start="25.71" data-duration="1.5" data-media-start="0" data-volume="0.6" data-track-index="4"></audio>
      <audio id="sfx-whoosh-funnel" class="clip" src="assets/Deep Whoosh 1.mp3" data-start="42.57" data-duration="1.5" data-media-start="0" data-volume="0.6" data-track-index="4"></audio>
      <audio id="sfx-boom-busted" class="clip" src="assets/Cinematic Boom Impact Warning.mp3" data-start="60.51" data-duration="2.6" data-media-start="0" data-volume="1.0" data-track-index="4" data-fade-out="0.6"></audio>
      <audio id="sfx-stamp-busted" class="clip" src="assets/thick-stamp.mp3" data-start="60.54" data-duration="0.95" data-media-start="0" data-volume="1.0" data-track-index="5"></audio>
      <audio id="sfx-stamp-busted2" class="clip" src="assets/thick-stamp.mp3" data-start="61.23" data-duration="0.95" data-media-start="0" data-volume="0.8" data-track-index="6"></audio>
      <audio id="sfx-stamp-amana" class="clip" src="assets/thick-stamp.mp3" data-start="70.23" data-duration="0.95" data-media-start="0" data-volume="0.85" data-track-index="4"></audio>
      <div id="hook" data-composition-id="hook" data-composition-src="compositions/hook.html" class="clip" data-start="0" data-duration="3.36" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:5"></div>
      <audio id="sfx-boom-hook" class="clip" src="assets/Cinematic Boom Impact Warning.mp3" data-start="1.0" data-duration="2.3" data-media-start="0" data-volume="0.9" data-track-index="4" data-fade-out="0.6"></audio>
      <audio id="sfx-stamp-hook-a" class="clip" src="assets/thick-stamp.mp3" data-start="2.05" data-duration="0.95" data-media-start="0" data-volume="0.9" data-track-index="5"></audio>
      <audio id="sfx-stamp-hook-b" class="clip" src="assets/thick-stamp.mp3" data-start="2.95" data-duration="0.95" data-media-start="0" data-volume="1.0" data-track-index="6"></audio>
      <div id="hook-neg" class="clip" data-start="2.9" data-duration="0.3" data-track-index="6" style="position:absolute;inset:0;background:#fff;mix-blend-mode:difference;opacity:0"></div>
      <div id="hit-bw" class="clip" data-start="60.568" data-duration="0.952" data-track-index="5" style="position:absolute;inset:0;background:#808080;mix-blend-mode:saturation"></div>
      <div id="hit-neg" class="clip" data-start="60.568" data-duration="0.952" data-track-index="6" style="position:absolute;inset:0;background:#fff;mix-blend-mode:difference;opacity:0"></div>
      <div id="hit-word" class="clip ap-title" data-start="60.568" data-duration="0.952" data-track-index="9" style="left:0;right:0;top:1280px;text-align:center;direction:ltr;font:700 230px 'AP Arabic';color:var(--ap-red);-webkit-text-stroke:0.04em var(--ap-red);z-index:5">BUSTED.</div>

    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      tl.set("#stage", {{ scale: 1, x: 0, y: 0 }}, 0);
      tl.to("#stage", {{ scale: 1.12, duration: 0.12, ease: "power3.out" }}, 1.03);
      tl.to("#stage", {{ x: 14, y: -10, duration: 0.04, yoyo: true, repeat: 5, ease: "none" }}, 1.05);
      tl.to("#stage", {{ scale: 1.22, duration: 0.1, ease: "power3.out" }}, 2.05);
      tl.to("#stage", {{ x: -16, y: 12, duration: 0.04, yoyo: true, repeat: 7, ease: "none" }}, 2.97);
      tl.set("#stage", {{ scale: 1, x: 0, y: 0 }}, 3.36);
      tl.set("#hook-neg", {{ opacity: 1 }}, 2.95); tl.set("#hook-neg", {{ opacity: 0 }}, 2.983); tl.set("#hook-neg", {{ opacity: 1 }}, 3.017); tl.set("#hook-neg", {{ opacity: 0 }}, 3.05);
      tl.to("#stage", {{ scale: 1.16, duration: 0.2, ease: "power3.out" }}, 33.96);
      tl.set("#stage", {{ scale: 1 }}, 37.21);
      tl.to("#stage", {{ scale: 1.2, duration: 0.1, ease: "power3.out" }}, 60.55);
      tl.to("#stage", {{ x: -16, y: 12, duration: 0.04, yoyo: true, repeat: 7, ease: "none" }}, 60.57);
      tl.set("#stage", {{ scale: 1, x: 0, y: 0 }}, 61.52);
{chr(10).join(gl)}
      tl.set("#hit-neg",{{opacity:1}},60.568);
      tl.set("#hit-neg",{{opacity:0}},60.601);
      tl.set("#hit-neg",{{opacity:1}},60.635);
      tl.set("#hit-neg",{{opacity:0}},60.668);
      tl.set("#hit-neg",{{opacity:1}},60.701);
      tl.set("#hit-neg",{{opacity:0}},60.735);
      tl.set("#hit-neg",{{opacity:1}},61.268);
      tl.set("#hit-neg",{{opacity:0}},61.301);
      tl.set({{}}, {{}}, {r(END)});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
''')
print("END",END,"captions",len(caps)); print([c[2] for c in caps[:25]])
