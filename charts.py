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
def atlas(fig,box,base,frame,col,title,ticks,labs,border):
    ax=fig.add_axes(box)
    base.plot(ax=ax,linewidth=0,color='#EDEDED')
    data=frame.dropna(subset=[col])
    cat=pd.cut(data[col],ticks,labels=False,right=False)
    data.plot(ax=ax,color=np.array(blues)[cat],lw=0,antialiased=False)
    border.boundary.plot(ax=ax,color='white',lw=.45)
    ax.axis('off')
    ax.set_title(title,fontsize=12,weight='bold',pad=6)
    x,y,w,h=box
    for j,c in enumerate(blues):
        fig.add_artist(plt.Rectangle((x+j*w/5,.145),w/5,.022,transform=fig.transFigure,color=c))
        fig.text(x+(j+.5)*w/5,.10,labs[j],ha='center',size=9)
fig=page('Transport access and housing prices in London','2015   |   Public transport accessibility and residential sale prices by census area',6.05)
g['kprice']=g.Median/1000
borders=g.dissolve(by='LAD11CD')
inf=np.inf
atlas(fig,[.032,.20,.45,.585],g,g,'AvPTAI2015','A   Accessibility index (PTAI)',[-inf,5,10,15,25,inf],['<5','5–<10','10–<15','15–<25','25+'],borders)
atlas(fig,[.52,.20,.45,.585],g,g,'kprice','B   Median sale price (£ thousands)',[-inf,300,400,500,700,inf],['<300','300–399','400–499','500–699','700+'],borders)
save(fig,'london/geography','Sources: TfL, Land Registry and London Datastore. Grey = no reported price. Contains OS and National Statistics data © 2011.')
def forest(fig,labels,pts,low,high,limits,unit,fmt):
    ax=fig.add_axes([.267,.235,.462,.53])
    grid(ax)
    ax.axvline(0,color='#65727F',lw=1,ls='--')
    ax.set_yticks(range(len(pts)),labels)
    ax.set_xlim(*limits)
    ax.set_ylim(len(pts)-.5,-.5)
    ax.set_xlabel(unit,labelpad=9)
    for j,(p,l,h) in enumerate(zip(pts,low,high)):
        color=navy if j%2==0 else '#486F8E'
        ax.errorbar(p,j,xerr=[[p-l],[h-p]],fmt='s',color=color,capsize=4,lw=1.65,markersize=6)
        ax.text(1.06,j,fmt.format(p,l,h),transform=ax.get_yaxis_transform(),va='center',fontsize=10.5)
    ax.text(1.06,-.53,'Estimate   [95% CI]',weight='bold',transform=ax.get_yaxis_transform(),fontsize=10)
fig=page('Price differences by model specification','Estimated percentage difference in median sale price for 10 additional points of transport accessibility',5.15)
forest(fig,['Unadjusted','Borough fixed effects','+ density and distance','Adjusted, at least 20 sales'],lm.pct,lm.lo,lm.hi,(-6.3,20),'Difference in sale price (%)','{:+.2f}   [{:+.2f}, {:+.2f}]')
save(fig,'london/estimates','Source: 2015 TfL and Land Registry data. Borough-clustered intervals. The first three models cover 4,714 areas, the fourth 2,520.')
fig=page('Housing affordability across 32 London boroughs','2015   |   Each point represents a borough. Higher ratios indicate a higher price relative to earnings.',5.65)
ax=fig.add_axes([.12,.205,.84,.60])
grid(ax,'y')
ax.scatter(b.AvPTAI2015,b.ratio,color=navy,s=44,edgecolor='white',lw=.65)
for _,row in b[b.LAD11NM.isin(['Kensington and Chelsea','Westminster','Islington','Tower Hamlets'])].iterrows():
    ax.annotate(row.LAD11NM,(row.AvPTAI2015,row.ratio),xytext=(-10,-3),textcoords='offset points',ha='right',size=9)
ax.set(xlabel='Median neighbourhood accessibility index (PTAI)',ylabel='Price-to-earnings ratio',ylim=(5,32))
ax.text(.02,.91,'Spearman ρ = 0.756',transform=ax.transAxes,weight='bold')
save(fig,'london/affordability','Sources: TfL and London Datastore. Earnings are residence-based. The City of London has no reported affordability ratio.')
v=ss.sort_values('gap_pp').copy()
fig=page('Regional employment growth and the industry benchmark','2009–2019   |   Growth relative to starting employment, with a common national growth rate for each industry',6.75)
ax=fig.add_axes([.266,.16,.50,.65])
grid(ax)
for j,(_,r) in enumerate(v.iterrows()):
    x1=100*r.benchmark/r.jobs_0
    x2=100*r.actual/r.jobs_0
    ax.plot([x1,x2],[j,j],color='#91A8BA',lw=2)
    ax.scatter(x1,j,s=43,facecolor='white',edgecolor=gray,zorder=3,label='Industry benchmark' if not j else None)
    ax.scatter(x2,j,s=29,color=navy,zorder=4,label='Observed growth' if not j else None)
    ax.text(1.155,j,f'{r.gap_pp:+.2f}',ha='right',va='center',transform=ax.get_yaxis_transform())
ax.set_yticks(range(12),v.region)
ax.set_ylim(-.7,11.7)
ax.set_xlabel('Job growth (%)',labelpad=8)
ax.text(1.155,12,'Gap (pp)',ha='right',transform=ax.get_yaxis_transform(),weight='bold')
ax.legend(ncol=2,frameon=False,loc='lower center',bbox_to_anchor=(.48,1.01))
save(fig,'regions/shift','Source: ONS, Region by industry labour productivity. Gap = observed growth less benchmark growth, in percentage points.')
fig=page('Specialisation and subsequent economic growth','Annualised difference for a 10% higher employment location quotient, with region, industry and year effects',6.55)
vals=rm.sort_values(['outcome','horizon','model'])
labs=['Jobs','Output per hour']
labels=[labs[int(r.outcome=='oph')]+' · '+str(r.horizon)+' yr'+(' (excl. London)' if r.model.startswith('Ex') else '') for r in vals.itertuples()]
forest(fig,labels,*[vals[c]*np.log(1.1) for c in ['beta','low','high']],(-.85,.85),'Annualised log change × 100','{:+.3f}   [{:+.3f}, {:+.3f}]')
save(fig,'regions/growth','Source: ONS, 1998–2019. Intervals use t critical values with 12 regional clusters or 11 when London is excluded.')
fig=page('Rent growth and recent moves across New York City','1,934 matched tracts   |   The panels show changes in rent and the share of residents who moved in the previous year.',6.8)
borders=ny.dissolve(by='borocode')
atlas(fig,[.036,.195,.44,.61],ny,z,'real_rent_growth','A   Real rent growth, 2010–14 to 2015–19 (%)',[-inf,0,5,10,20,inf],['<0','0–<5','5–<10','10–<20','20+'],borders)
atlas(fig,[.523,.195,.44,.61],ny,z,'mobility','B   Recent movers, 2015–19 (%)',[-inf,5,8,11,15,inf],['<5','5–<8','8–<11','11–<15','15+'],borders)
save(fig,'nyc/spatial','Sources: US Census Bureau, ACS five-year estimates and NYC Open Data. Grey = excluded areas. Recent moves do not identify displacement.')
fig=page('Spatial clustering of real rent growth','Global Moran’s I by neighbourhood definition, with 999 one-sided permutations for each estimate',5.2)
ax=fig.add_axes([.115,.21,.83,.49])
for tag,col,marker in [('Raw',navy,'o'),('Winsorised','#6B8799','s')]:
    h=mi[mi.series==tag]
    ax.plot(h.k,h.I,color=col,marker=marker,label=tag,ls='-' if tag=='Raw' else '--')
    for r in h.itertuples():ax.annotate(f'{r.I:.3f}',(r.k,r.I),xytext=(0,8),textcoords='offset points',ha='center',color=col)
ax.set(xticks=[4,8,12],ylim=(0,.082),xlabel='Nearest neighbours',ylabel='Global Moran’s I')
grid(ax,'y')
ax.legend(frameon=False,loc='lower center',bbox_to_anchor=(.5,1.01),ncol=2)
save(fig,'nyc/clustering','Sources: ACS and NYC Open Data. Winsorisation caps real rent growth at the 1st and 99th percentiles. All six estimates are below 0.07.')
