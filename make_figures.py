"""Reproduce analytical figures. No observations or fitted parameters are used."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parent
F=ROOT/'figures'
D=ROOT/'data'
D.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'serif','font.size':10,'axes.titlesize':11,
    'axes.labelsize':10,'legend.fontsize':9,'pdf.fonttype':42,'ps.fonttype':42,
    'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#737b80',
    'axes.linewidth':.6,'xtick.major.width':.6,'ytick.major.width':.6,
    'savefig.bbox':'tight','axes.titlelocation':'left'})
colors=['#19394C','#286963','#A4603D']
data={}
def finish(fig,name):
    fig.savefig(F/(name+'.pdf'))
    fig.savefig(F/(name+'.png'),dpi=220)
    plt.close(fig)

H=np.arange(0,81,dtype=float);cost=20.;deltas=[.25,.5,1.]
s=np.linspace(1,100,200); fractions=[.1,.25,.5]
fig,axs=plt.subplots(1,2,figsize=(7.6,3.1),layout='constrained')
ax=axs[0]
for d,c in zip(deltas,colors):
    ax.plot(H,H*d-cost,color=c,label=fr'$\Delta={d:g}$')
    ax.plot(cost/d,0,'o',color=c,ms=4)
ax.axhline(0,color='#999999',lw=.6)
ax.set(xlabel='Future uses, H',ylabel='Net value (common units)',title='A  Amortization',xlim=(0,80))
ax.legend(frameon=False,loc='upper left')
ax=axs[1]
for f,c in zip(fractions,colors):
    ax.plot(s,1/(f+(1-f)/s),color=c,label=fr'$f={f:g}$')
ax.set(xlabel='Component speedup, s',ylabel='Total speedup',title='B  Unchanged cycle cost',xlim=(1,100),ylim=(1,10.2))
ax.legend(frameon=False,loc='center right')
finish(fig,'resources')
data['Amortization']={'columns':['H (uses)','C (value units)','Delta 0.25 net value','Delta 0.5 net value','Delta 1 net value'],
 'rows':[[float(h),cost,*[float(h*d-cost) for d in deltas]] for h in H],
 'formula':'Net value = H * Delta - C; C=20. Analytical illustration; no empirical measurements.'}
data['Bottleneck']={'columns':['s (component speedup)','Total speedup f=0.1','Total speedup f=0.25','Total speedup f=0.5'],
 'rows':[[float(x),*[float(1/(f+(1-f)/x)) for f in fractions]] for x in s],
 'formula':'Total speedup = 1/(f+(1-f)/s); f is unchanged fraction of baseline cycle time.'}

t=np.linspace(0,7,141);alpha=.25;c0=1.;ps=[.5,1.,1.5]
vals=[(c0**(1-p)+(1-p)*alpha*t)**(1/(1-p)) if p!=1 else c0*np.exp(alpha*t) for p in ps]
n=np.arange(41);a=.15;x0=.1;x=1-(1-x0)*(1-a)**n;inc=a*(1-x0)*(1-a)**n
fig,axs=plt.subplots(1,2,figsize=(7.6,3.15),layout='constrained')
ax=axs[0]
for p,v,c in zip(ps,vals,colors):ax.plot(t,v,color=c,label=fr'$p={p:g}$')
ax.set(xlabel='Time (normalized units)',ylabel='Capability index, C (log scale)',title='A  Power-law feedback',yscale='log',xlim=(0,7),ylim=(.9,90))
ax.set_yticks([1,2,5,10,20,50]);ax.set_yticklabels(['1','2','5','10','20','50'])
ax.legend(frameon=False,loc='upper left')
ax=axs[1]
ax.plot(n,x,color=colors[0],label=r'Index $x_n$')
ax.plot(n,inc,color=colors[2],label=r'Increment $x_{n+1}-x_n$')
ax.axhline(1,color='#999999',lw=.6,ls=':')
ax.set(xlabel='Improvement round, n',ylabel='Dimensionless value',title='B  Saturating improvement',xlim=(0,40),ylim=(0,1.05))
ax.legend(frameon=False,loc='center right')
finish(fig,'dynamics')
data['Power growth']={'columns':['t (normalized units)','C p=0.5','C p=1','C p=1.5'],
 'rows':[[float(t[i]),*[float(v[i]) for v in vals]] for i in range(len(t))],
 'formula':'dC/dt=0.25*C^p; C(0)=1. Solutions in manuscript. p=1.5 has ideal singularity t=8.'}
data['Saturation']={'columns':['n (round)','Index x_n','Increment x_next minus x_n'],
 'rows':[[int(n[i]),float(x[i]),float(inc[i])] for i in range(len(n))],
 'formula':'x_n=1-(1-0.1)*(1-0.15)^n; increment=0.15*(1-0.1)*(1-0.15)^n.'}

T=np.arange(1,10001);q=.001;delta=.05
constant=-np.expm1(T*np.log1p(-q))
schedule=delta/(T*(T+1))
scheduled=-np.expm1(np.cumsum(np.log1p(-schedule)))
bound=delta*T/(T+1)
fig,ax=plt.subplots(figsize=(7,3.2),layout='constrained')
ax.plot(T,constant,color=colors[2],label=r'Constant hazard: $q=10^{-3}$')
ax.plot(T,scheduled,color=colors[0],label=r'Summable hazard: $q_t=0.05/[t(t+1)]$')
ax.plot(T,bound,color=colors[1],ls='--',label=r'Bound: $0.05T/(T+1)$')
ax.set(xscale='log',xlabel='Accepted transitions, T (log scale)',ylabel='Probability or probability bound',xlim=(1,10000),ylim=(0,1.02))
ax.legend(frameon=False,loc='upper left')
zoom=ax.inset_axes([.10,.27,.35,.28])
zoom.plot(T,scheduled,color=colors[0],lw=1)
zoom.plot(T,bound,color=colors[1],ls='--',lw=1)
zoom.set(xscale='log',xlim=(10,10000),ylim=(.045,.0505))
zoom.set_xticks([10,1000]);zoom.set_yticks([.045,.050]);zoom.tick_params(labelsize=7)
zoom.text(.97,.10,'Summable schedule (zoom)',transform=zoom.transAxes,ha='right',fontsize=7,bbox=dict(facecolor='white',edgecolor='none',pad=1))
finish(fig,'validation')
data['Validation']={'columns':['T (transitions)','Constant hazard risk','Summable hazard q_T','Summable exact cumulative risk','Cumulative union bound'],
 'rows':[[int(T[i]),float(constant[i]),float(schedule[i]),float(scheduled[i]),float(bound[i])] for i in range(len(T))],
 'formula':'Constant risk=1-(1-0.001)^T; q_t=0.05/[t(t+1)]; exact=1-product(1-q_t); bound=0.05*T/(T+1).'}
(D/'analytical_data.json').write_text(json.dumps(data,indent=2))
print('Created 3 analytical figures and their exact numerical data.')
