from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import norm, chi2
O = Path(__file__).resolve().parent
d = pd.read_csv(O/"tracts.csv",dtype={"county":str})
BASE=['baseline_mobility','baseline_renter_share','log_income','baseline_education','log_pop','baseline_age65_share']
CHANGES=['housing_growth','vacancy_change','renter_share_change','large_building_change','education_change','real_income_growth']
MODELS={};ALL=[]
def fit(name,frame,outcome,predictors,weighted=False):
 t=frame[[outcome,*predictors,'county','pop_14']].dropna()
 X=pd.concat([t[predictors].astype(float),pd.get_dummies(t.county,prefix='borough',drop_first=True,dtype=float)],axis=1);X.insert(0,'Intercept',1.)
 z=X.to_numpy();y=t[outcome].to_numpy();w=t.pop_14.to_numpy() if weighted else np.ones(len(t));w=w/w.mean()
 zw=z*np.sqrt(w[:,None]);yw=y*np.sqrt(w);iv=np.linalg.inv(zw.T@zw);beta=iv@zw.T@yw
 assert np.allclose(beta,np.linalg.lstsq(zw,yw,rcond=None)[0],atol=1e-6,rtol=1e-6)
 err=yw-zw@beta;lev=np.einsum('ij,jk,ik->i',zw,iv,zw)
 cov=iv@(zw.T@((err/(1-lev))[:,None]**2*zw))@iv
 se=np.sqrt(np.diag(cov));p=2*norm.sf(abs(beta/se))
 table=pd.DataFrame({'term':X.columns,'coefficient':beta,'HC3_SE':se,'p_value':p,'CI_lower':beta-1.96*se,'CI_upper':beta+1.96*se})
 j=[list(X.columns).index(c) for c in CHANGES];bv=beta[j];cv=cov[np.ix_(j,j)];wald=float(bv@np.linalg.inv(cv)@bv)
 r2=float(1-err@err/np.sum(w*(y-np.average(y,weights=w))**2))
 MODELS[name]={'N':len(t),'outcome':outcome,'R_squared':r2,'weighted':weighted,'joint_change_test':{'chi_square':wald,'df':len(j),'p_value':float(chi2.sf(wald,len(j)))},'terms':table.to_dict('records')}
 table.to_csv(O/f'{name}.csv',index=False);table.insert(0,'model',name);ALL.append(table)
 print(name,len(t),'R2',round(r2,4),'joint_p',chi2.sf(wald,len(j)),flush=True)
# All six concurrent changes are entered together; baseline-adjusted partial
# associations are reported without selecting models by significance.
rentx=[*CHANGES,*BASE,'log_baseline_rent'];mobx=['real_rent_growth',*CHANGES,*BASE]
fit('rent_change_full',d,'real_rent_growth',rentx)
fit('mobility_full',d,'mobility',mobx)
mask=np.ones(len(d),dtype=bool);cutoffs={}
for c in ['housing_growth','real_rent_growth','real_income_growth']:
 lo,hi=d[c].quantile([.01,.99]);cutoffs[c]=[lo,hi];mask &= d[c].between(lo,hi).to_numpy()
trim=d.loc[mask]
fit('rent_change_trimmed',trim,'real_rent_growth',rentx)
fit('mobility_trimmed',trim,'mobility',mobx)
fit('rent_change_population_weighted',d,'real_rent_growth',rentx,True)
fit('mobility_population_weighted',d,'mobility',mobx,True)
pd.concat(ALL,ignore_index=True).to_csv(O/'all_urban_change_models.csv',index=False)
