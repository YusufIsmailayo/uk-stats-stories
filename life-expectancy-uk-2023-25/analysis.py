import os, urllib.request
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Official data file (ONS, provisional 2023 to 2025 edition). Downloaded once, then reused.
URL="https://www.ons.gov.uk/file?uri=/peoplepopulationandcommunity/healthandsocialcare/healthandlifeexpectancies/datasets/lifeexpectancyforlocalareasoftheuk/between2001to2003and2023and2025provisional/lifeexpectancylocalareasuk.xlsx"
HERE=os.path.dirname(os.path.abspath(__file__))
F=os.path.join(HERE,"data","lifeexpectancylocalareasuk.xlsx")
OUT=os.path.join(HERE,"charts")+os.sep
os.makedirs(os.path.dirname(F),exist_ok=True); os.makedirs(OUT,exist_ok=True)
if not os.path.exists(F):
    req=urllib.request.Request(URL,headers={"User-Agent":"Mozilla/5.0"})
    with urllib.request.urlopen(req) as r, open(F,"wb") as f: f.write(r.read())
LOCAL=["Non-metropolitan district","Unitary authority","Metropolitan district","London borough","Council area","Local government district"]
SRC="Source: ONS, Life expectancy for local areas of the UK, 2001 to 2003 to 2023 to 2025 (provisional 2023 to 2025 edition)"
d=pd.read_excel(F,sheet_name="1",header=8)
d=d[(d["Age group"]=="<1")&d["Area type"].isin(LOCAL)&d.Sex.isin(["Male","Female"])].copy()
print("local-area rows",len(d),"areas per period (last):",d[d.Period=="2023 to 2025"].groupby("Sex")["Area code"].nunique().to_dict())
periods=list(d.Period.unique())
def gap(df,lo=2.5,hi=97.5):
    return np.percentile(df.LE,hi)-np.percentile(df.LE,lo)
# 1. headline check: P2.5-P97.5 gap
rows=[]
for s in ["Male","Female"]:
    for p in periods:
        x=d[(d.Sex==s)&(d.Period==p)]
        rows.append(dict(sex=s,period=p,n=len(x),gap_p2_5_97_5=gap(x),max_min=x.LE.max()-x.LE.min(),iqr=np.percentile(x.LE,75)-np.percentile(x.LE,25),sd=x.LE.std(),mean=x.LE.mean(),p2_5=np.percentile(x.LE,2.5),p97_5=np.percentile(x.LE,97.5)))
g=pd.DataFrame(rows); g.to_csv(os.path.join(HERE,"gap_by_period.csv"),index=False)
print(g.round(2).to_string())
for s,off in [("Male",7.0),("Female",6.1)]:
    r=g[(g.sex==s)].set_index("period")
    print(s,"rebuilt 2023-25 gap %.2f vs official %.1f; change vs 2017-19 %.2f; vs 2020-22 %.2f"%(r.loc["2023 to 2025","gap_p2_5_97_5"],off,r.loc["2023 to 2025","gap_p2_5_97_5"]-r.loc["2017 to 2019","gap_p2_5_97_5"],r.loc["2023 to 2025","gap_p2_5_97_5"]-r.loc["2020 to 2022","gap_p2_5_97_5"]))
# conservative checks: other measures change vs 2017-19
for s in ["Male","Female"]:
    r=g[g.sex==s].set_index("period")
    for m in ["max_min","iqr","sd"]:
        print(s,m,"2017-19 %.2f 2023-25 %.2f change %.2f"%(r.loc["2017 to 2019",m],r.loc["2023 to 2025",m],r.loc["2023 to 2025",m]-r.loc["2017 to 2019",m]))
    print(s,"2001-03 gap %.2f"%r.loc["2001 to 2003","gap_p2_5_97_5"], "peak period",r.gap_p2_5_97_5.idxmax(),"%.2f"%r.gap_p2_5_97_5.max())
# Share of areas at/above 2017-19 level
pv=d[d.Period.isin(["2017 to 2019","2023 to 2025"])].pivot_table(index=["Area code","Area name","Country","Sex"],columns="Period",values="LE").dropna().reset_index()
pv["chg"]=pv["2023 to 2025"]-pv["2017 to 2019"]
for s in ["Male","Female"]:
    x=pv[pv.Sex==s]; print(s,"areas",len(x),"share >= 2017-19: %.1f%%"%(100*(x.chg>=0).mean()))
# 2. where widest: country gaps and extremes, change by country (LE of areas)
for s in ["Male","Female"]:
    x=pv[pv.Sex==s]
    print(s,"mean change 2017-19 to 2023-25 by country");print(x.groupby("Country").chg.agg(["count","mean","median"]).round(2).to_string())
    a=d[(d.Sex==s)&(d.Period=="2023 to 2025")]
    print(s,"within-country P2.5-97.5 gap 2023-25");print(a.groupby("Country").apply(lambda z:pd.Series({"n":len(z),"gap_p5_95":gap(z,5,95),"max-min":z.LE.max()-z.LE.min()})).round(2).to_string())
    b=d[(d.Sex==s)&(d.Period=="2017 to 2019")]
    print(s,"within-country gap 2017-19");print(b.groupby("Country").apply(lambda z:pd.Series({"n":len(z),"gap_p5_95":gap(z,5,95),"max-min":z.LE.max()-z.LE.min()})).round(2).to_string())
    print(s,"top5 2023-25");print(a.nlargest(5,"LE")[["Area name","Country","LE","LCI","UCI"]].to_string())
    print(s,"bottom5 2023-25");print(a.nsmallest(5,"LE")[["Area name","Country","LE","LCI","UCI"]].to_string())
    print(s,"bottom 10 countries count / top 10 countries");print(a.nsmallest(10,"LE").Country.value_counts().to_dict(),a.nlargest(10,"LE").Country.value_counts().to_dict())
    print(s,"biggest falls vs 2017-19");print(x.nsmallest(5,"chg")[["Area name","Country","2017 to 2019","2023 to 2025","chg"]].round(2).to_string())
    print(s,"bottom-10% mean change vs top-10%: ")
    q=x["2017 to 2019"]; lo=x[q<=q.quantile(.1)].chg.mean(); hi=x[q>=q.quantile(.9)].chg.mean(); print("  lowest-decile areas %.2f, highest-decile %.2f"%(lo,hi))
# regional (England) gap using Region rows
R=pd.read_excel(F,sheet_name="1",header=8)
R=R[(R["Age group"]=="<1")&(R["Area type"]=="Region")&R.Sex.isin(["Male","Female"])]
rr=R[R.Period.isin(["2017 to 2019","2023 to 2025"])].pivot_table(index=["Area name","Sex"],columns="Period",values="LE").round(2); print(rr.to_string())
# CHARTS
plt.rcParams.update({"font.size":10})
fig,ax=plt.subplots(figsize=(9,5.2))
for s,c in [("Male","#1f5fa8"),("Female","#c4511f")]:
    r=g[g.sex==s]; ax.plot(r.period,r.gap_p2_5_97_5,marker="o",color=c,label=s)
ax.set_xticks(range(len(periods)));ax.set_xticklabels(periods,rotation=60,ha="right",fontsize=8)
i=periods.index("2017 to 2019");ax.axvline(i,color="grey",ls="--",lw=1);ax.text(i+.1,ax.get_ylim()[0]+.1,"pre-pandemic\n(2017-19)",fontsize=8,color="grey")
ax.set_ylabel("Gap between 97.5th and 2.5th percentile area (years)");ax.set_xlabel("Three-year period");ax.legend()
ax.set_title("The gap in life expectancy between UK local areas is wider than before the pandemic")
fig.text(.01,.01,SRC,fontsize=7);fig.tight_layout(rect=(0,.03,1,1));fig.savefig(OUT+"chart-1-gap-over-time.png",dpi=150);plt.close()
fig,axs=plt.subplots(1,2,figsize=(11,5),sharey=False)
cols={"England":"#1f5fa8","Scotland":"#6a3d9a","Wales":"#2a9d4a","Northern Ireland":"#e0a000"}
for ax,s in zip(axs,["Male","Female"]):
    a=d[(d.Sex==s)&(d.Period=="2023 to 2025")]
    for c,col in cols.items():
        y=a[a.Country==c].LE; ax.scatter([c]*len(y),y,s=12,alpha=.6,color=col)
    ax.set_title(s);ax.set_ylabel("Life expectancy at birth (years)");ax.set_xlabel("Country");ax.tick_params(axis="x",labelsize=8)
fig.suptitle("England holds the top ten places; Scotland has 7 of the bottom ten (2023 to 2025)")
fig.text(.01,.01,SRC,fontsize=7);fig.tight_layout(rect=(0,.03,1,.95));fig.savefig(OUT+"chart-2-areas-by-country.png",dpi=150);plt.close()
fig,axs=plt.subplots(1,2,figsize=(11,5.5))
for ax,s in zip(axs,["Male","Female"]):
    a=d[(d.Sex==s)&(d.Period=="2023 to 2025")].sort_values("LE")
    t=pd.concat([a.head(8),a.tail(8)])
    ax.barh(t["Area name"],t.LE,color=["#c4511f"]*8+["#1f5fa8"]*8);ax.set_xlim(70,90)
    ax.set_title(s);ax.set_xlabel("Life expectancy at birth (years)");ax.set_ylabel("Local area");ax.tick_params(axis="y",labelsize=8)
fig.suptitle("Lowest and highest 8 local areas: 8.1 years (women) and 9.4 years (men) separate the extremes (2023 to 2025)")
fig.text(.01,.01,SRC,fontsize=7);fig.tight_layout(rect=(0,.03,1,.95));fig.savefig(OUT+"chart-3-extremes.png",dpi=150);plt.close()
