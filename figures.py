"""Draw standalone, accessible SVG figures from the published tract extract."""
from pathlib import Path
from html import escape
import pandas as pd

root = Path(__file__).resolve().parent
out = root / "figures"
out.mkdir(exist_ok=True)
d = pd.read_csv(root / "tracts.csv")
m = pd.read_csv(root / "all_urban_change_models.csv")
ink, red, paper, muted, rule = "#291D2C", "#AA3526", "#FBF7ED", "#665C60", "#DED5CA"
peach = "#F3A58A"
serif = "Georgia,DejaVu Serif,serif"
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
    (out/f"{name}.svg").write_text("\n".join(parts+["</svg>"]),encoding="utf8")

def header(number,title,sub,h=474):
    begin(h,title)
    text(42,42,f"FIG. 0{number}     /     NEW YORK CITY",16,red,sans,"start",700)
    line(337,36,1038,36)
    text(40,97,title,36,ink,serif)
    text(42,135,sub,20,muted)

header(1,"Rent growth varied widely within boroughs",
       "Inflation-adjusted growth in median gross rent, 2010–14 to 2015–19")
names={5:"Bronx",47:"Brooklyn",61:"Manhattan",81:"Queens",85:"Staten Island"}
b=d.groupby(d.county.map(names)).real_rent_growth.quantile([.25,.5,.75]).unstack().sort_values(.5,ascending=False)
X=lambda v: 360+v*26
for v in range(-5,21,5):
    line(X(v),197,X(v),411,muted if v==0 else rule)
    text(X(v),439,f"{v}%",17,muted,sans,"middle")
line(45,172,84,172,peach,10)
text(97,178,"Middle 50% of tracts",18)
dot(311,172,7,red)
text(327,178,"Median",18)
text(1037,178,"MEDIAN",15,red,sans,"end",700)
for i,(name,(lo,mid,hi)) in enumerate(b.iterrows()):
    y=218+i*44
    text(42,y+7,name,21)
    line(X(lo),y,X(hi),y,peach,12)
    dot(X(mid),y,10,paper)
    dot(X(mid),y,7,red)
    text(1037,y+7,f"{mid:.2f}%",21,red,sans,"end",700)
finish("boroughs")

header(2,"Mobility fell least where rents rose fastest",
       "Mean share of residents who moved in the past year, by real rent growth quintile",490)
q=d.groupby(pd.qcut(d.real_rent_growth,5,labels=False))[["baseline_mobility","mobility"]].mean()
for i,(c,t) in enumerate([(muted,"2010–14"),(red,"2015–19")]):
    dot(53+144*i,175,7,c)
    text(70+144*i,181,t,19)
text(1037,181,"CHANGE (PP)",16,red,sans,"end",700)
X=lambda v:239+(v-7)*155
for v in range(7,12):
    line(X(v),204,X(v),426)
    text(X(v),455,f"{v}%",18,muted,sans,"middle")
for i,(a,b) in enumerate(q.values):
    y=221+47*i
    text(42,y+7,["Lowest fifth","Second","Middle","Fourth","Highest fifth"][i],21)
    line(X(b),y,X(a),y,"#BAA79F",4)
    for x,c,offset,anchor in [(a,muted,14,"start"),(b,red,-14,"end")]:
        dot(X(x),y,7,c)
        text(X(x)+offset,y+6,f"{x:.2f}",17,c,sans,anchor,700)
    text(1037,y+7,f"{b-a:+.2f}",21,red,sans,"end",700)
finish("quintiles")

header(3,"The association holds across three models",
       "Mobility difference per 10 percentage points of real rent growth, with 95% confidence intervals",405)
s=m[(m.term=="real_rent_growth") & m.model.str.startswith("mobility_")]
X=lambda v: 315+v*1420
for v in [0,.1,.2,.3]:
    line(X(v),190,X(v),340,muted if v==0 else rule)
    text(X(v),369,f"{v:.1f}",18,muted,sans,"middle")
for x,t in [(42,"MODEL"),(315,"MOBILITY (PP)"),(844,"ESTIMATE  [95% CI]")]:
    text(x,177,t,16,red,sans,"start",700)
for i,r in enumerate(s.itertuples()):
    y=219+51*i
    text(42,y+7,["Full sample","Trimmed sample","Population weighted"][i],20)
    lo,v,hi=r.CI_lower*10,r.coefficient*10,r.CI_upper*10
    line(X(lo),y,X(hi),y,red,3)
    for x in [lo,hi]:line(X(x),y-7,X(x),y+7,red,2)
    dot(X(v),y,9,red)
    text(1037,y+7,f"{v:.3f}  [{lo:.3f}, {hi:.3f}]",19,ink,sans,"end",700)
finish("robustness")
