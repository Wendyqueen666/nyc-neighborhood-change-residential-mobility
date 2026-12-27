"""Run from this directory. Source URLs are in sources.json. No personal records."""
import json, subprocess
from pathlib import Path
import pandas as pd, numpy as np, geopandas as gp
from scipy.stats import spearmanr
import statsmodels.formula.api as sm
from scipy.spatial import cKDTree
for name,url in json.load(open("sources.json")).items():
    if not Path(name).exists():
        subprocess.run(["curl","-fLsS","--retry","3",url,"-o",name],check=True)
for name in ['london','regions','nyc']:
    Path(name).mkdir(exist_ok=True)
def fit(label,data,formula,x,group):
    m=sm.ols(formula,data,missing='raise').fit(cov_type="cluster",cov_kwds={"groups":data[group]},use_t=True)
    return dict(model=label,n=int(m.nobs),clusters=data[group].nunique(),beta=m.params[x],se=m.bse[x],
                low=m.conf_int().loc[x,0],high=m.conf_int().loc[x,1],p=m.pvalues[x])
def export(d,name):
    d.to_csv(name+'.csv',index=False,float_format='%.9g')
    if len(d)<10:print(d.to_string(index=False))
# London. Join 2011 LSOA identifiers, then aggregate access independently of price availability.
g=gp.read_file('zip://gis.zip!statistical-gis-boundaries-london/ESRI/LSOA_2011_London_gen_MHW.shp')
g=g.merge(pd.read_csv('pt.csv'),left_on='LSOA11CD',right_on='LSOA2011',validate='1:1')
assert len(g)==4835
prices=pd.read_csv('prices.csv',low_memory=False)
p=prices[prices.Year=='Year ending Dec 2015'].pivot(index='Code',columns='Measure',values='Value').apply(pd.to_numeric,errors='coerce')
g=g.merge(p,left_on='LSOA11CD',right_index=True,validate='1:1',how='left')
b=g.groupby(['LAD11CD','LAD11NM']).AvPTAI2015.median().reset_index()
r=pd.read_excel('ratio.xlsx',sheet_name=1)
r=r[r['New Code'].astype(str).str.startswith('E09')]
b=b.merge(r[['New Code',2015]].rename(columns={2015:'ratio'}),left_on='LAD11CD',right_on='New Code',validate='1:1')
b['ratio']=pd.to_numeric(b.ratio,errors='coerce')
b=b.dropna()
export(b,'london/boroughs')
print('Borough rank correlation',len(b),spearmanr(b.AvPTAI2015,b.ratio))
d=g[(g.Median>0)&(g.POPDEN>0)].copy()
d['access']=d.AvPTAI2015/10
d['density']=np.log(d.POPDEN)
d['price']=np.log(d.Median)
d['distance']=d.geometry.centroid.distance(gp.GeoSeries.from_xy([530000],[180000],crs=g.crs).iloc[0])/1000
export(d[['LSOA11CD','LAD11NM','AvPTAI2015','PTAL','Median','Sales','POPDEN','distance']],'london/areas')
full='price ~ access + density + distance + I(distance**2) + C(LAD11NM)'
models=[('Unadjusted',d,'price ~ access'),('Borough effects',d,'price ~ access + C(LAD11NM)'),
        ('Density and distance + FE',d,full),('20+ transactions',d[d.Sales>=20],full)]
lm=pd.DataFrame([fit(n,t,f,'access','LAD11NM') for n,t,f in models])
lm[['pct','lo','hi']]=100*np.expm1(lm[['beta','low','high']].values)
export(lm,'london/models')
# UK: omit UK and services totals from industry cells, retain the UK benchmark.
def sheet(tab):
    z=pd.read_excel('prod.xls',sheet_name=tab,header=None)
    df=z.iloc[7:,1:].astype(float)
    df.index=z.iloc[7:,0].astype(int)
    df.columns=pd.MultiIndex.from_arrays([z.iloc[5,1:].ffill(),z.iloc[6,1:]],names=['region','sector'])
    return df
jobs=sheet('Jobs')
hour=sheet('OpH (CVM)')
rows=[]
for reg,sec in jobs.columns:
    if reg=='UK' or sec.startswith(('All','G-J')):continue
    j=jobs[reg,sec]
    rel=(j/jobs[reg,'All Industries'])/(jobs['UK',sec]/jobs['UK','All Industries'])
    for y in j.index:
        rows.append([reg,sec.split(':')[0],y,j[y],hour[reg,sec][y],rel[y],jobs['UK',sec][y]])
u=pd.DataFrame(rows,columns=['region','industry','year','jobs','oph','lq','uk_jobs'])
assert len(u)==12*16*22 and u[['jobs','oph','lq']].min().min()>0
u['log_lq']=np.log(u.lq)
for h in [1,3]:
    for col in ['jobs','oph']:
        u[col+str(h)]=100*np.log(u.groupby(['region','industry'])[col].shift(-h)/u[col])/h
export(u,'regions/panel')
models=[]
for h in [1,3]:
    for col in ['jobs','oph']:
        y=col+str(h)
        sample=u.dropna(subset=[y])
        for tag,t in [('All regions',sample),('Excluding London',sample[sample.region!='London'])]:
            row=fit(tag,t,y+' ~ log_lq + C(region) + C(year) + C(industry)','log_lq','region')
            models.append(dict(outcome=col,horizon=h,**row))
rm=pd.DataFrame(models)
export(rm,'regions/models')
# Shift-share: compare job gains against national sector growth.
base=u[u.year==2009].merge(u[u.year==2019],on=['region','industry'],suffixes=('_0','_1'))
base['benchmark']=base.jobs_0*(base.uk_jobs_1/base.uk_jobs_0-1)
base['actual']=base.jobs_1-base.jobs_0
ss=base.groupby('region')[['jobs_0','benchmark','actual']].sum().reset_index()
ss['gap_pp']=100*(ss.actual-ss.benchmark)/ss.jobs_0
export(ss,'regions/shift_share')
print(ss.sort_values('gap_pp').iloc[[0,-1]])
# NYC. Use the existing public tract extract. Project coordinates before finding neighbours.
a=pd.read_csv('tracts.csv',dtype={'geoid':str,'county':str})
ny=gp.read_file('ny.geojson').to_crs(32618)
ny['geoid']='36'+ny.borocode.astype(str).map({'1':'061','2':'005','3':'047','4':'081','5':'085'})+ny.ct2010.str.zfill(6)
z=ny.merge(a,on='geoid',validate='1:1').sort_values('geoid')
assert len(z)==1934
coords=np.c_[z.centroid.x,z.centroid.y]
rows=[]
for k in [4,8,12]:
    ids=cKDTree(coords).query(coords,k+1)[1][:,1:]
    for label,v in [('Raw',z.real_rent_growth),('Winsorised',z.real_rent_growth.clip(*z.real_rent_growth.quantile([.01,.99])))]:
        rng=np.random.default_rng(2026)
        def moran(x):return (x@x[ids].mean(axis=1))/(x@x)
        x=(v-v.mean()).to_numpy()
        I=moran(x)
        sims=np.array([moran(rng.permutation(x)) for _ in range(999)])
        rows.append((k,label,I,(1+(sims>=I).sum())/1000))
mi=pd.DataFrame(rows,columns=['k','series','I','p_upper'])
export(mi,'nyc/moran')
z['lower']=(z.log_income<z.log_income.median()).astype(int)
z['stock']=z.housing_growth-z.housing_growth.median()
formula='mobility ~ real_rent_growth * lower + real_rent_growth * stock + vacancy_change + renter_share_change + large_building_change + education_change + real_income_growth + baseline_mobility + baseline_renter_share + log_income + baseline_education + log_pop + baseline_age65_share + C(county)'
inter=[]
for tag,frame in [('All',z),('Trimmed',z[z.real_rent_growth.between(*z.real_rent_growth.quantile([.01,.99]))])]:
    mod=sm.ols(formula,frame).fit(cov_type='HC3')
    for term in ['real_rent_growth','real_rent_growth:lower','real_rent_growth:stock']:
        inter.append([tag,term,len(frame),mod.params[term],*mod.conf_int().loc[term],mod.pvalues[term]])
export(pd.DataFrame(inter,columns=['sample','term','n','beta','low','high','p']),'nyc/interactions')
exec(Path('charts.py').read_text())
