"""Build the three figures from the analysis tables; run after analysis.py."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
out = root / "figures"
out.mkdir(exist_ok=True)
ink, teal, orange, blue = "#142F48", "#00796F", "#BF501F", "#4168AB"
mpl.rcParams.update({"font.size":12,"text.color":ink,"axes.labelcolor":ink,
    "xtick.color":ink,"ytick.color":ink,"svg.hashsalt":"research","svg.fonttype":"path"})

def page(num,title,subtitle):
    fig = plt.figure(figsize=(11,4.9), facecolor="#F8FAFC")
    fig.text(.045,.9,section+"    /    "+num,weight="bold",size=10,color=teal)
    fig.text(.045,.79,title,weight="bold",size=19)
    fig.text(.045,.714,subtitle,size=12)
    return fig

def style(ax,axis="x"):
    ax.set_facecolor("none")
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,pad=8)
    ax.set_axisbelow(True)
    ax.grid(axis=axis,color="#D7E1E9")

def save(fig,name):
    fig.savefig(out/(name+".svg"),metadata={"Date":None})
    plt.close(fig)

def intervals(fig,labels,values,lo,hi,places,name):
    ax=fig.add_axes([.29,.14,.53,.50])
    style(ax)
    ax.axvline(0,color=ink,lw=1.4,ls="--")
    for j,(v,l,h) in enumerate(zip(values,lo,hi)):
        color = teal if l>0 else orange if h<0 else blue
        ax.plot([l,h],[j,j],lw=4,color=color,solid_capstyle="round")
        ax.scatter(v,j,s=125,color=color,edgecolor="white",zorder=3)
        ax.text(1.07,j,f"{v:+.{places}f}",transform=ax.get_yaxis_transform(),
                va="center",weight="bold",color=color)
    ax.set_yticks(range(len(labels)),labels)
    ax.set_ylim(len(labels)-.5,-.5)
    ax.locator_params(axis="x",nbins=6)
    save(fig,name)

section="NEW YORK CITY    /    ACS 2010–14 AND 2015–19"
d=pd.read_csv(root/"tracts.csv")
m=pd.read_csv(root/"all_urban_change_models.csv")
names={5:"Bronx",47:"Brooklyn",61:"Manhattan",81:"Queens",85:"Staten Island"}
b=d.groupby(d.county.map(names)).real_rent_growth.agg(["median","size"]).sort_values("median")
fig=page("01","Typical rent growth varied across boroughs",
         "Median real rent growth across sampled tracts  •  Each tract counts equally")
ax=fig.add_axes([.29,.14,.62,.50])
style(ax)
ax.barh(b.index,b["median"],height=.52,color=teal)
for j,v in enumerate(b["median"]):
    ax.text(v+.18,j,f"{v:.2f}%",va="center",weight="bold")
ax.set_yticks(range(5),[f"{k}  ({n})" for k,n in b["size"].items()])
ax.set_xlim(0,12)
ax.xaxis.set_major_formatter(mpl.ticker.PercentFormatter(100,0))
save(fig,"boroughs")

q=d.groupby(pd.qcut(d.real_rent_growth,5,labels=False)).mobility.mean()
fig=page("02","Mobility was higher in tracts with faster rent growth",
         "Mean share of residents who moved in the past year  •  Unadjusted tract averages")
ax=fig.add_axes([.11,.18,.84,.46])
style(ax,"y")
ax.bar(range(5),q,width=.60,color=[blue]*4+[teal])
for j,v in enumerate(q):
    ax.text(j,v+.26,f"{v:.2f}%",ha="center",weight="bold")
ax.set_xticks(range(5),["Lowest 20%","Q2","Q3","Q4","Highest 20%"])
ax.set_ylim(0,12)
ax.yaxis.set_major_formatter(mpl.ticker.PercentFormatter(100,0))
fig.text(.53,.038,"Real rent growth quintile",ha="center",size=11)
save(fig,"quintiles")

s=m[(m.term=="real_rent_growth") & m.model.str.startswith("mobility_")]
fig=page("03","The adjusted association persists across three models",
         "Mobility in percentage points per 10-point increase in rent growth  •  95% HC3 intervals")
intervals(fig,["Full sample","Trimmed sample","Population weighted"],
          s.coefficient*10,s.CI_lower*10,s.CI_upper*10,3,"robustness")
