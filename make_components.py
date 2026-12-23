"""Redraw Hyperagents v2, Table 4 (PDF p.39), not a replication."""
from pathlib import Path
import csv
from statistics import median
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
P=Path(__file__).parent
with (P/'data/hyperagents_transfer.csv').open() as f:
    rows=list(csv.DictReader(f))
ink,grey,teal='#19394C','#596168','#286963'
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'text.color':ink,'pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(7.1,2.86))
fig.subplots_adjust(left=.217,right=.88,bottom=.22,top=.88)
for i,r in enumerate(rows):
    runs=[float(r['run'+str(j)]) for j in range(1,6)]
    y=3-i
    assert median(runs)==float(r['median'])
    color=teal if i>1 else grey
    if i:ax.axhline(y+.5,color='#dce3e4',lw=.65)
    ax.plot([min(runs),max(runs)],[y]*2,c='#bac2c7',linewidth=.9)
    # Stack coincident or adjacent observations, preserving the exact x values.
    pts=[]
    for x in sorted(runs):
        for delta in [.195,-.195,.365,-.365]:
            if all(abs(x-z)>.021 or j!=delta for z,j in pts):
                pts.append((x,delta))
                break
    assert len(pts)==5
    for x,j in pts:
        ax.scatter(x,y+j,s=19,facecolor='white',edgecolor=color,lw=1.1,zorder=4)
    ax.scatter(median(runs),y,marker='D',s=21,color=color,zorder=5)
    ax.text(.79,y,r['median'],va='center',ha='right',color=color,fontsize=9.3,weight='bold')
ax.set(xticks=[i/10 for i in range(8)],yticks=range(4),yticklabels=[r['component'] for r in rows[::-1]],xlim=(-.016,.71),ylim=(-.51,3.5))
ax.set_xlabel('Test gain over starting agent (imp@50)',color=ink,labelpad=6)
ax.grid(axis='x',color='#E9ECED',lw=.7)
ax.set_axisbelow(True)
ax.spines[['top','left','right']].set_visible(False)
ax.spines['bottom'].set_color('#bac2c7')
ax.tick_params(length=0,pad=7,axis='both',colors=ink)
ax.text(-.038,3.75,'Transferred',ha='right',va='center',weight='bold')
ax.text(.79,3.75,'Median',ha='right',va='center',weight='bold')
for ext in ('pdf','png'):
    fig.savefig(P/'figures'/('components.'+ext),bbox_inches='tight',dpi=210)

