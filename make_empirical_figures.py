from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter
P=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.labelcolor':'#19394C','text.color':'#19394C','xtick.color':'#596168','ytick.color':'#19394C','axes.edgecolor':'#BAC2C7','pdf.fonttype':42,'savefig.facecolor':'white'})
ink='#596168';teal='#286963';gray='#CBD0D3'
tasks=['HotpotQA','IFBench','HoVer','PUPA','AIME-2025','LiveBench-Math']
g=[62.33,38.61,52.33,91.85,32.00,51.95];r=[43.33,35.88,38.67,86.66,38.00,51.26];b=[6871,3593,7051,2426,1839,1839]
y=np.arange(6)
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.2,3.35),gridspec_kw={'width_ratios':[1.65,1],'wspace':.21},sharey=True)
for yi,a,c in zip(y,r,g):ax.plot([a,c],[yi,yi],color=gray,lw=2.5,zorder=1)
ax.scatter(r,y,s=35,color=ink,label='GRPO',zorder=3);ax.scatter(g,y,s=35,color=teal,label='GEPA',zorder=3)
ax.set(yticks=y,yticklabels=tasks,xlim=(20,101),xticks=[20,40,60,80,100],xlabel='Reported task score (0–100 scale)')
ax.invert_yaxis();ax.set_ylim(5.5,-.6);ax.grid(axis='x',color='#E8EAEC',lw=.7);ax.set_axisbelow(True);ax.tick_params(axis='y',length=0)
ax.set_title('A  Task outcomes',loc='left',fontsize=10,fontweight='bold',pad=14)
for yi,v in enumerate(b):bx.plot([v,24000],[yi,yi],color=gray,lw=2.5)
bx.scatter([24000]*6,y,s=35,color=ink,zorder=3);bx.scatter(b,y,s=35,color=teal,zorder=3)
bx.set_xscale('log');bx.set_xlim(1300,43000);bx.set_xticks([2000,8000,24000],['2,000','8,000','24,000']);bx.minorticks_off();bx.tick_params(axis='y',length=0);bx.grid(axis='x',color='#E8EAEC',lw=.7);bx.set_axisbelow(True)
bx.set_xlabel('Allocated optimization rollouts');bx.set_title('B  Search budget',loc='left',fontsize=10,fontweight='bold',pad=14)
fig.legend(*ax.get_legend_handles_labels(),loc='upper center',bbox_to_anchor=(.59,1.00),ncol=2,frameon=False,fontsize=9)
fig.subplots_adjust(left=.18,right=.98,bottom=.18,top=.84)
for ext in ['pdf','png']:fig.savefig(P/'figures'/('gepa_evidence.'+ext),dpi=200,bbox_inches='tight')
plt.close(fig)
fig,ax=plt.subplots(figsize=(6.8,2.35))
vals=[.610,.640];lo=[.510,.550];hi=[.680,.720]
for i in range(2):ax.errorbar(vals[i],i,xerr=[[vals[i]-lo[i]],[hi[i]-vals[i]]],fmt='o',color=[ink,teal][i],capsize=4,lw=1.6,ms=6)
ax.set(yticks=[0,1],yticklabels=['Original initialization','Transfer initialization'],xlim=(.45,.77),xticks=[.45,.50,.55,.60,.65,.70,.75],xlabel='Median test score (95% bootstrap confidence interval)',ylim=(1.65,-.55))
ax.grid(axis='x',color='#E8EAEC',lw=.7);ax.set_axisbelow(True);ax.tick_params(axis='y',length=0)
ax.text(.98,.04,'Reported endpoint difference: p > 0.05',transform=ax.transAxes,ha='right',fontsize=8,color=ink)
fig.subplots_adjust(left=.26,right=.98,top=.93,bottom=.26)
for ext in ['pdf','png']:fig.savefig(P/'figures'/('transfer_endpoints.'+ext),dpi=200,bbox_inches='tight')
plt.close(fig)
data={'GEPA':{'source':'Agrawal et al., GEPA, v2, Table 1, PDF page 8. https://arxiv.org/abs/2507.19457v2','notes':'Qwen3 8B. Scores retain task-specific metrics; do not pool. Rollouts are allocated optimization budgets, not equal compute. No confidence intervals supplied in Table 1.','columns':['Task','GRPO score (0–100)','GEPA score (0–100)','GRPO allocated rollouts','GEPA allocated rollouts'],'rows':[[t,r[i],g[i],24000,b[i]] for i,t in enumerate(tasks)]},'HyperAgents':{'source':'Zhang et al., Hyperagents, v2, Figure 4, PDF p. 13. https://arxiv.org/abs/2603.19461v2','notes':'Olympiad-level math grading after 200 iterations. Medians over 5 runs, 95% bootstrap CIs from 1000 resamples. Best agents selected on validation. Reported Wilcoxon signed-rank p > 0.05.','columns':['Initialization','Median test score','95% CI lower','95% CI upper','Iterations','Repeated runs'],'rows':[['Original',.610,.510,.680,200,5],['Transfer',.640,.550,.720,200,5]]}}
(P/'data/empirical_data.json').write_text(json.dumps(data,indent=2))
