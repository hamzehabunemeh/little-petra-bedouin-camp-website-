import random, os, uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
OUT="/tmp/brandwork/brand"
NIGHT="#14171F"; NIGHT2="#262B38"; SAND="#EFE6D4"; GOLD="#C9A25E"; WHITE="#FFFFFF"
FONTS={k:f"/tmp/fonts/{k}.ttf" for k in ("Cinzel","Jost","Amiri","ReemKufi")}
_cache={}
def text_path(text,font,size,x,y,track=0.0,anchor="middle",rtl=False):
    """returns (svg path d, width). track in em."""
    if font not in _cache:
        blob=hb.Blob.from_file_path(FONTS[font]); face=hb.Face(blob); f=hb.Font(face)
        _cache[font]=(f,TTFont(FONTS[font]),face.upem)
    f,tt,upem=_cache[font]
    buf=hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(f,buf,{"kern":True,"liga":True})
    gs=tt.getGlyphSet(); order=tt.getGlyphOrder()
    sc=size/upem; tr=track*upem
    infos,poss=buf.glyph_infos,buf.glyph_positions
    total=sum(p.x_advance for p in poss)+tr*(len(poss)-1 if not rtl else 0)
    w=total*sc
    x0 = x - w/2 if anchor=="middle" else (x if anchor=="start" else x-w)
    pen=SVGPathPen(gs); cx=0
    for i,(inf,pos) in enumerate(zip(infos,poss)):
        name=order[inf.codepoint]
        t=TransformPen(pen,(sc,0,0,-sc,x0+(cx+pos.x_offset)*sc,y-pos.y_offset*sc))
        gs[name].draw(t)
        cx+=pos.x_advance+(tr if not rtl else 0)
    return pen.getCommands(), w

random.seed(7)
PTS=[(62,150),(70,141),(78,135),(86,128),(92,121),(99,114),(107,108),(115,104),(123,107),(130,113),(137,117),(144,122),
     (72,160),(84,150),(96,140),(108,128),(120,122),(132,130),(142,140),(90,165),(104,155),(118,145),(130,152),(66,172),(80,172),(140,165),(115,170),(100,175),(126,166),(112,135),
     (58,162),(146,152),(76,152),(124,138),(102,128),(88,140),(136,176),(56,176)]
RAD=[random.choice([1.3,1.6,2.0]) for _ in PTS]
MTN="M40 190V150c8-14 18-22 30-18 6-18 20-28 34-22 6-10 22-14 32-2 8-4 16 0 22 10V190z"
STAR="M100 58l2.2 6.6 6.8.2-5.4 4.1 2 6.6-5.6-4-5.6 4 2-6.6-5.4-4.1 6.8-.2z"
uid=[0]
def mark(line, mtn, lights, mono=False):
    """mark group in 200x200 space. mono: mountain solid in `mtn` with lights knocked out."""
    uid[0]+=1; i=uid[0]
    dots="".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for (x,y),r in zip(PTS,RAD))
    if mono:
        inner=f'''<mask id="m{i}"><rect x="0" y="0" width="200" height="200" fill="#fff"/><g fill="#000">{dots}</g></mask>
<path d="{MTN}" fill="{mtn}" mask="url(#m{i})"/>'''
    else:
        inner=f'<path d="{MTN}" fill="{mtn}"/><g fill="{lights}">{dots}</g>'
    return f'''<defs><clipPath id="a{i}"><path d="M52 182V92a48 48 0 0 1 96 0v90z"/></clipPath></defs>
<g clip-path="url(#a{i})">{inner}</g>
<path d="M52 182V92a48 48 0 0 1 96 0v90" fill="none" stroke="{line}" stroke-width="2.4"/>
<path d="M44 182h112" stroke="{line}" stroke-width="2.4"/>
<path d="{STAR}" fill="{line}"/>'''

SCHEMES={ # name: (bg, text, accent(line/sub), mountain, lights, mono)
 "dark": (NIGHT, SAND, GOLD, NIGHT2, GOLD, False),
 "light":(SAND, NIGHT, GOLD, NIGHT, GOLD, False),
 "gold": (None, GOLD, GOLD, GOLD, None, True),
 "white":(None, WHITE, WHITE, WHITE, None, True),
 "black":(None, NIGHT, NIGHT, NIGHT, None, True),
}
def svg(vb,body,bg,w=None,h=None,title="Little Petra Bedouin Camp"):
    b=f'<rect x="{vb[0]}" y="{vb[1]}" width="{vb[2]}" height="{vb[3]}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(map(str,vb))}"><title>{title}</title>{b}{body}</svg>\n'

def stacked(s):
    bg,tx,ac,mt,li,mono=SCHEMES[s]
    W=640
    g=f'<g transform="translate({W/2-100*1.25} 0) scale(1.25)">{mark(ac,mt,li,mono)}</g>'
    d1,_=text_path("LITTLE PETRA","Cinzel",56,W/2,300,track=0.2)
    d2,w2=text_path("BEDOUIN CAMP","Jost",17,W/2,340,track=0.5)
    d3,_=text_path("مخيم البترا الصغيرة البدوي","ReemKufi",31,W/2,396,rtl=True)
    lx=W/2-w2/2-22
    lines=f'<path d="M{lx-46} 334h46M{W/2+w2/2+22} 334h46" stroke="{ac}" stroke-width="1.4"/>'
    body=g+f'<path d="{d1}" fill="{tx}"/><path d="{d2}" fill="{ac}"/>{lines}<path d="{d3}" fill="{tx}"/>'
    return svg((0,40,W,390),body,bg)

def horizontal(s):
    bg,tx,ac,mt,li,mono=SCHEMES[s]
    g=f'<g transform="translate(-30 -40) scale(1.0)">{mark(ac,mt,li,mono)}</g>'
    X=150
    d1,w1=text_path("LITTLE PETRA","Cinzel",50,X,78,track=0.18,anchor="start")
    d2,w2=text_path("BEDOUIN CAMP","Jost",15,X+2,108,track=0.5,anchor="start")
    d3,w3=text_path("مخيم البترا الصغيرة البدوي","ReemKufi",25,X+w1-6,150,rtl=True,anchor="end")
    rule=f'<path d="M{X+w2+16} 103H{X+w1-8}" stroke="{ac}" stroke-width="1.2"/>'
    W=X+w1+10
    body=g+f'<path d="{d1}" fill="{tx}"/><path d="{d2}" fill="{ac}"/>{rule}<path d="{d3}" fill="{tx}"/>'
    return svg((0,0,round(W),160),body,bg)

def icon(s):
    bg,tx,ac,mt,li,mono=SCHEMES[s]
    return svg((20,37,160,160),mark(ac,mt,li,mono),bg)

def favicon():
    # simplified, bolder mark on a rounded night tile
    dots=[(80,150),(96,140),(112,132),(126,142),(70,166),(92,162),(116,156),(136,164),(104,172),(122,120)]
    d="".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{GOLD}"/>' for x,y in dots)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><title>Little Petra Bedouin Camp</title>
<rect width="200" height="200" rx="40" fill="{NIGHT}"/>
<defs><clipPath id="fa"><path d="M50 180V96a50 50 0 0 1 100 0v84z"/></clipPath></defs>
<g clip-path="url(#fa)"><path d="M40 190V148c8-14 18-22 30-18 6-18 20-28 34-22 6-10 22-14 32-2 8-4 16 0 22 10V190z" fill="{NIGHT2}"/>{d}</g>
<path d="M50 180V96a50 50 0 0 1 100 0v84" fill="none" stroke="{GOLD}" stroke-width="7"/>
<path d="M38 180h124" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/>
<path d="M100 54l3.5 10.5 11 .3-8.7 6.6 3.2 10.6-9-6.3-9 6.3 3.2-10.6-8.7-6.6 11-.3z" fill="{GOLD}"/>
</svg>\n'''

for d in ("logo","logo-horizontal","icon","favicon"): os.makedirs(f"{OUT}/{d}",exist_ok=True)
for s in SCHEMES:
    open(f"{OUT}/logo/little-petra-logo-{s}.svg","w").write(stacked(s))
    open(f"{OUT}/logo-horizontal/little-petra-logo-horizontal-{s}.svg","w").write(horizontal(s))
    open(f"{OUT}/icon/little-petra-icon-{s}.svg","w").write(icon(s))
open(f"{OUT}/favicon/favicon.svg","w").write(favicon())
print("done")
