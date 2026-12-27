"""Executed in the namespace of study.py."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.ticker import PercentFormatter
from matplotlib.colors import ListedColormap
navy='#163F64'
gray='#536474'
blues=['#DAE7F1','#ACCBE2','#71A2C7','#3975A5','#113F68']
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'text.color':'#151B22','axes.labelcolor':gray,'xtick.color':gray,'ytick.color':gray,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#ABB4BE','xtick.major.size':0,'ytick.major.size':0})
def page(title,sub,h=4.95):
    fig=plt.figure(figsize=(11,h))
    fig.text(.035,1-.34/h,title,fontsize=15,fontfamily='DejaVu Serif',weight='bold')
    fig.text(.035,1-.64/h,sub,fontsize=10.5,color=gray)
    return fig
def save(fig,name,source):
    fig.text(.035,.15/fig.get_figheight(),source,fontsize=8.5,color=gray)
    fig.savefig(name+'.png',dpi=160,facecolor='white',transparent=False)
    plt.close(fig)
def grid(ax,axis='x'):
    ax.grid(axis=axis,color='#E1E6EB',lw=.7)
    ax.set_axisbelow(True)
def map5(fig,box,frame,col,label,unit,fmt):
    ax=fig.add_axes(box)
    frame.plot(ax=ax,color='#EEEEEE',linewidth=0)
    t=frame.dropna(subset=[col])
    val,edges=pd.qcut(t[col],5,labels=False,retbins=True)
    t.plot(ax=ax,color=np.array(blues)[val],linewidth=0,antialiased=False)
    ax.set_axis_off()
    ax.set_title(label,fontsize=11,weight='bold',pad=4)
    x,y,w,h=box
    fig.text(x+w/2,y-.032,unit,ha='center',size=9)
    for j,c in enumerate(blues):
        fig.add_artist(plt.Rectangle((x+j*w/5,y-.075),w/5,.026,transform=fig.transFigure,color=c))
        lab=(('< ' if j==0 else '≥ ')+format(edges[max(1,j)],fmt))
        fig.text(x+(j+.5)*w/5,y-.115,lab,ha='center',size=9)
fig=page('Transport access and house prices in Greater London','2015  |  Lower-layer super output areas (LSOAs) grouped into quintiles for each measure',5.9)
map5(fig,[.04,.22,.435,.58],g,'AvPTAI2015','A    Public transport access','Average accessibility index (PTAI)','.1f')
g['kprice']=g.Median/1000
map5(fig,[.535,.22,.435,.58],g,'kprice','B    Median sale price','£ thousands',',.0f')
save(fig,'london/geography','Sources: TfL, HM Land Registry and GLA London Datastore. Light grey indicates missing prices. Contains OS and National Statistics data © 2011.')
fig=page('House prices and access at two geographic scales','A  |  Estimated price difference for 10 additional PTAI points                  B  |  Borough medians and resident earnings',5.1)
ax=fig.add_axes([.20,.24,.29,.52])
for j,r in lm.iterrows():
    ax.plot([r.lo,r.hi],[j,j],color=navy,lw=1.6)
    ax.scatter(r.pct,j,s=38,color=navy)
    ax.text(r.pct,j-.19,f'{r.pct:+.2f}%',ha='center',size=9)
ax.set_yticks(range(4),['Unadjusted','Borough effects','+ density & distance','20+ sales, adjusted'],fontsize=9)
ax.set_ylim(3.4,-.6)
ax.axvline(0,color=gray,ls='--',lw=1)
grid(ax)
ax.set_xlabel('Price difference (%) with 95% interval')
ax=fig.add_axes([.60,.24,.355,.52])
ax.scatter(b.AvPTAI2015,b.ratio,color=navy,alpha=.8,s=24)
for _,row in b[b.ratio>20].iterrows():
    ax.annotate(row.LAD11NM,(row.AvPTAI2015,row.ratio),xytext=(-5,-3),textcoords='offset points',ha='right',size=8)
ax.set(xlabel='Median neighbourhood PTAI',ylabel='House price / annual earnings',ylim=(5,32))
grid(ax,'y')
save(fig,'london/estimates','Borough-clustered intervals. Panel B uses 32 boroughs with reported ratios (Spearman ρ = 0.756). Sources: TfL, GLA, Land Registry and ONS.')
# UK
fig=page('Regional job growth relative to industry mix','Actual growth less the change expected from national industry trends, 2009–2019  |  Percentage points',6)
ax=fig.add_axes([.26,.15,.65,.68])
v=ss.sort_values('gap_pp')
ax.barh(v.region,v.gap_pp,color=[navy if x>0 else '#90A7BB' for x in v.gap_pp],height=.58)
for j,x in enumerate(v.gap_pp):
    ax.text(x+(.24 if x>0 else -.24),j,f'{x:+.2f}',ha='left' if x>0 else 'right',va='center',size=9)
ax.axvline(0,lw=.8,color='black')
ax.set_xlim(-13,12)
grid(ax)
save(fig,'regions/shift','Source: ONS, Region by industry labour productivity. Each benchmark holds the regional employment mix at its 2009 composition.')
fig=page('Industrial specialisation and subsequent growth','Estimated annual log growth difference for a 10% higher location quotient, with 95% confidence intervals',4.9)
for no,lab in enumerate(['Employment','Real output per hour']):
    ax=fig.add_axes([.253+.374*no,.215,.312,.51])
    ax.set_title(lab,size=11,weight='bold')
    fr=rm[rm.outcome==['jobs','oph'][no]]
    for j,(_,row) in enumerate(fr.iterrows()):
        l,middle,h=np.log(1.1)*row[['low','beta','high']].values.astype(float)
        ax.plot([l,h],[j,j],lw=1.8,color=navy)
        ax.scatter(middle,j,s=40,color=navy)
    ax.set_yticks(range(4),['One year · all regions','One year · excl. London','Three years · all regions','Three years · excl. London'] if not no else ['']*4)
    ax.set(xlim=(-.85,.85),ylim=(3.45,-.45),xlabel='Annual log points × 100')
    ax.axvline(0,ls='--',lw=1,color=gray)
    grid(ax)
save(fig,'regions/growth','Source: ONS, 1998–2019. Separate region, industry and year effects. Inference uses 12 regional clusters (11 excluding London).')
fig=page('Where did real rents rise in New York City?','2010–14 to 2015–19  |  Inflation-adjusted growth in median gross rent across 1,934 census tracts',6.35)
ax=fig.add_axes([.025,.085,.56,.77])
ny.plot(ax=ax,color='#EBEBEB',linewidth=0)
cuts=[-np.inf,0,5,10,20,np.inf]
z.plot(ax=ax,color=np.array(blues)[pd.cut(z.real_rent_growth,cuts,labels=False,right=False)],lw=0,antialiased=False)
ax.axis('off')
ax=fig.add_axes([.61,.46,.35,.36]);ax.axis('off')
for j,(c,t) in enumerate(zip(blues+['#EBEBEB'],['Below 0%','0 to <5%','5 to <10%','10 to <20%','20% and above','Outside sample'])):
    ax.add_patch(plt.Rectangle((.02,.88-.15*j),.105,.095,color=c))
    ax.text(.18,.92-.15*j,t,va='center')
ax=fig.add_axes([.62,.17,.31,.22])
for tag,col,marker in [('Raw',navy,'o'),('Winsorised',gray,'s')]:
    h=mi[mi.series==tag]
    ax.plot(h.k,h.I,color=col,marker=marker,label=tag)
ax.set(xticks=[4,8,12],ylim=(0,.085),xlabel='Nearest neighbours',ylabel="Moran’s I")
grid(ax,'y')
ax.legend(frameon=False,loc='upper center',bbox_to_anchor=(.5,1.36),ncol=2,fontsize=9)
save(fig,'nyc/spatial','Sources: US Census Bureau, ACS five-year estimates and NYC Open Data, 2010 Census Tracts. Winsorisation caps growth at the 1st and 99th percentiles.')
