"""Draw standalone, accessible SVG figures from the published tract extract."""
from pathlib import Path
from html import escape
import pandas as pd
import cairosvg

root = Path(__file__).resolve().parent
out = root / "figures"
out.mkdir(exist_ok=True)
d = pd.read_csv(root / "tracts.csv")
m = pd.read_csv(root / "all_urban_change_models.csv")
ink, navy, paper, muted, rule = "#16191C", "#284761", "#FFFFFF", "#49535D", "#DDE2E6"
gray = "#B9C5CE"
serif = "Times New Roman,Liberation Serif,serif"
sans = "Arial,Liberation Sans,sans-serif"
parts = []
add = parts.append

def rect(x,y,w,h,c):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')

def line(x,y,u,v,c=rule,w=1):
    add(f'<path d="M{x} {y}L{u} {v}" stroke="{c}" stroke-width="{w}"/>')

def dot(x,y,r,c):
    add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')

def text(x,y,s,size=20,c=ink,font=sans,anchor="start",weight=400):
    add(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{font}" font-weight="{weight}" font-size="{size}" fill="{c}">{escape(str(s))}</text>')

def begin(h,title,bg=paper):
    parts.clear()
    add(f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="{h}" viewBox="0 0 1080 {h}" role="img"><title>{escape(title)}</title>')
    rect(0,0,1080,h,bg)

def finish(name):
    svg = "\n".join(parts+["</svg>"]).encode("utf8")
    cairosvg.svg2png(bytestring=svg,write_to=str(out/f"{name}-white.png"),output_width=2160,background_color="white")

def header(number,title,sub,h=474):
    begin(h,title)
    text(540,51,f"Figure {number}. {title}",30,ink,serif,"middle",700)
    text(540,90,sub,20,muted,sans,"middle")

header(1,"Real Rent Growth by Borough",
       "Change in inflation-adjusted median gross rent between 2010–14 and 2015–19",440)
add('<g transform="translate(0,-35)">')
names={5:"Bronx",47:"Brooklyn",61:"Manhattan",81:"Queens",85:"Staten Island"}
b=d.groupby(d.county.map(names)).real_rent_growth.quantile([.25,.5,.75]).unstack().sort_values(.5,ascending=False)
X=lambda v: 360+v*26
for v in range(-5,21,5):
    line(X(v),197,X(v),411,muted if v==0 else rule)
    text(X(v),439,f"{v}%",17,muted,sans,"middle")
line(45,172,84,172,gray,6)
text(97,178,"Interquartile range",18)
dot(311,172,7,navy)
text(327,178,"Median",18)
text(1037,178,"Median (%)",15,navy,sans,"end",700)
for i,(name,(lo,mid,hi)) in enumerate(b.iterrows()):
    y=218+i*44
    text(42,y+7,name,21)
    line(X(lo),y,X(hi),y,gray,6)
    dot(X(mid),y,10,paper)
    dot(X(mid),y,7,navy)
    text(1037,y+7,f"{mid:.2f}%",21,navy,sans,"end",700)
add("</g>")
finish("boroughs")

header(2,"Residential Mobility by Real Rent Growth Quintile",
       "Mean share of residents who moved within the previous year (%)",520)
q=d.groupby(pd.qcut(d.real_rent_growth,5,labels=False))[["baseline_mobility","mobility"]].mean()
for i,(color,label) in enumerate([(gray,"2010–2014"),(navy,"2015–2019")]):
    rect(370+i*190,117,29,16,color)
    text(411+i*190,132,label,20)
for tick in range(0,13,2):
    y=425-tick*21
    line(85,y,1025,y,rule if tick else ink)
    text(67,y+6,tick,19,muted,sans,"end")
for i,row in enumerate(q.values):
    center=179+i*188
    for v,x,c in zip(row,[center-34,center+34],[gray,navy]):
        y=425-v*21
        rect(x-30,y,60,425-y,c)
        text(x,y-10,f"{v:.2f}",19,ink,sans,"middle")
    text(center,459,["Q1 (lowest)","Q2","Q3","Q4","Q5 (highest)"][i],20,ink,sans,"middle")
text(555,500,"Real rent growth quintile",20,ink,sans,"middle")
finish("quintiles")

header(3,"Rent Growth and Residential Mobility Across Specifications",
       "Estimated mobility difference (percentage points) per 10-point increase in real rent growth",375)
add('<g transform="translate(0,-25)">')
s=m[(m.term=="real_rent_growth") & m.model.str.startswith("mobility_")]
X=lambda v: 315+v*1420
for v in [0,.1,.2,.3]:
    line(X(v),190,X(v),340,muted if v==0 else rule)
    text(X(v),369,f"{v:.1f}",18,muted,sans,"middle")
for x,t in [(42,"Specification"),(315,"Mobility (pp)"),(844,"Estimate [95% CI]")]:
    text(x,177,t,19,ink,sans,"start",700)
for i,r in enumerate(s.itertuples()):
    y=219+51*i
    text(42,y+7,["Full sample","Trimmed sample","Population weighted"][i],20)
    lo,v,hi=r.CI_lower*10,r.coefficient*10,r.CI_upper*10
    line(X(lo),y,X(hi),y,navy,2)
    for x in [lo,hi]:line(X(x),y-7,X(x),y+7,navy,2)
    rect(X(v)-6,y-6,12,12,navy)
    text(1037,y+7,f"{v:.3f}  [{lo:.3f}, {hi:.3f}]",19,ink,sans,"end",700)
add("</g>")
finish("robustness")
