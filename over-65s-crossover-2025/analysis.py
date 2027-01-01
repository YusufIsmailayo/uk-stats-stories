"""Over-65s and under-18s in the UK: when do the lines cross, and where have they crossed already?
Downloads three ONS files (once), prints every figure, writes areas_by_year.csv and draws the charts."""
import os, io, re, zipfile, urllib.request
from concurrent.futures import ProcessPoolExecutor
import pandas as pd

HERE=os.path.dirname(os.path.abspath(__file__)); DATA=os.path.join(HERE,"data"); OUT=os.path.join(HERE,"charts")
BASE="https://www.ons.gov.uk/file?uri=/peoplepopulationandcommunity/populationandmigration/"
EST=BASE+"populationestimates/datasets/populationestimatesforukenglandandwalesscotlandandnorthernireland/"
FILES={"myebtablesuk20112025.xlsx":EST+"mid2011tomid2025/myebtablesuk20112025.xlsx",
       "ukpopulationestimates18382025.xlsx":EST+"ukpopulationestimates1838to2025/ukpopulationestimates18382025.xlsx",
       "uk1.zip":BASE+"populationprojections/datasets/z1zippedpopulationprojectionsdatafilesuk/2024based/uk1.zip"}
VARIANTS={"ppp":"principal","ppl":"low migration","pph":"high migration","ppz":"zero net migration","plp":"low life expectancy","php":"high life expectancy","lpp":"low fertility","hpp":"high fertility"}
YEARS=list(range(2011,2026))

def fetch():
    os.makedirs(DATA,exist_ok=True); os.makedirs(OUT,exist_ok=True)
    for n,u in FILES.items():
        p=os.path.join(DATA,n)
        if not os.path.exists(p):
            with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"})) as r, open(p,"wb") as f: f.write(r.read())

def first_int(a):
    m=re.match(r"\s*(\d+)",str(a)); return int(m.group(1)) if m else None

def read_sheet(args):
    f,s,skip=args
    d=pd.read_excel(os.path.join(DATA,f),sheet_name=s,header=skip); d.columns=[str(c).strip() for c in d.columns]; return d

def read_proj(v):
    with zipfile.ZipFile(os.path.join(DATA,"uk1.zip")) as z:
        d=pd.read_excel(io.BytesIO(z.read(f"uk_{v}_machine_readable.xlsx")),sheet_name="Population")
    d.columns=[str(c) for c in d.columns]; d["a"]=d["Age"].map(first_int)
    g=d.groupby("a")[[str(y) for y in range(2024,2031)]].sum()
    return v,g.loc[:17].sum(),g.loc[65:].sum()

def month(t):                       # t in years, mid-year = 30 June
    return (pd.Timestamp("2025-06-30")+pd.Timedelta(days=365.25*(t-2025))).strftime("%d %b %Y")

def cross(y,g):                     # linear crossing of a gap (65+ minus under 18)
    for i in range(len(y)-1):
        if g[i]<0<=g[i+1]: return y[i]+(-g[i])/(g[i+1]-g[i])

def main():
    fetch()
    H="ukpopulationestimates18382025.xlsx"; M="myebtablesuk20112025.xlsx"
    with ProcessPoolExecutor(4) as ex:
        sheets=list(ex.map(read_sheet,[(H,"Table 3",1),(H,"Table 2",1),(H,"Table 5",1),(H,"Table 8",1),(M,"MYEB1",1),(M,"MYEB4",1)]))
        proj=dict((v,(u,o)) for v,u,o in ex.map(read_proj,VARIANTS))
    uk,t2,t5,t8,la,nat=sheets
    # 1. UK history
    uk=uk[uk["Sex"]=="Persons"].copy(); uk["a"]=uk["Age"].map(first_int); uk=uk.dropna(subset=["a"])
    yc=[c for c in uk.columns if c.startswith("Mid-")]
    g=uk.groupby("a")[yc].sum().T; g.index=[int(re.search(r"\d{4}",i).group()) for i in g.index]; g=g.sort_index()
    band=lambda a,b:g.loc[:,(g.columns>=a)&(g.columns<=b)].sum(axis=1)
    u18,o65=band(0,17),band(65,200); gap=o65-u18
    print("== 1. UK, under 18 v 65 and over"); print(pd.DataFrame({"u18":u18,"o65":o65,"gap":gap}).loc[[1971,1981,1991,2001,2011]+list(range(2015,2026))].astype(int).to_string())
    print("any year 1971-2025 with 65+ ahead of under 18:",bool((gap>0).any()),"| largest under-18 count since 2000:",int(u18.loc[2000:].max()),"in",u18.loc[2000:].idxmax())
    for a,b in((2011,2025),(2024,2025)):
        print(f"change {a}-{b}: under 18 {int(u18[b]-u18[a]):+d}, 65+ {int(o65[b]-o65[a]):+d}, gap {int(gap[b]-gap[a]):+d}, share from 65+ growth {100*(o65[b]-o65[a])/(gap[b]-gap[a]):.0f}%")
    print("== definitions: first year 65+ exceeds children defined as under N, and mid-2025 gap")
    for n in(15,16,18,20):
        c=band(0,n-1); d=o65-c; w=d[d>0]; print(f"under {n}: first year {w.index[0] if len(w) else None}; mid-2025 gap {int(d[2025]):+d}; always ahead since then: {bool((d.loc[w.index[0]:]>0).all()) if len(w) else None}")
    print("== before 1971: 65+ against under 15s (fewer than under 18s, so a stricter test)")
    for nm,t in(("UK quinary",t2),("GB quinary",t5),("E&W quinary",t8)):
        t=t[t["Sex"]=="Persons"].copy(); t["a"]=t["Age"].map(first_int); t=t.dropna(subset=["a"]); c=[k for k in t.columns if k.startswith("Mid-")]
        t[c]=t[c].apply(pd.to_numeric,errors="coerce"); q=t.groupby("a")[c].sum(); r=q[q.index>=65].sum()/q[q.index<15].sum(); r=r.replace([float("inf")],float("nan")).dropna()
        print(nm,"| ages",sorted(t["a"].unique())[:4],"to",t["a"].max(),"| years",c[-1],"to",c[0],"| highest ratio 65+ / under 15: %.2f in %s"%(r.max(),r.idxmax()))
    # 2. crossover date
    print("== 2. crossover date"); rows=[]
    for v,(u,o) in proj.items():
        y=list(range(2024,2031)); p=[float(o[str(k)]-u[str(k)]) for k in y]
        e=[float(gap[2025])]
        for i in range(1,len(y)-1): e.append(e[-1]+p[i+1]-p[i])
        a,b=cross(y,p),cross(y[1:],e); rows.append((VARIANTS[v],int(p[1]),int(p[2]),month(a),int(e[1]),month(b)))
    print(pd.DataFrame(rows,columns=["variant","proj gap 2025","proj gap 2026","as published","rolled gap 2026","from mid-2025 estimate"]).to_string(index=False))
    pu,po=proj["ppp"]
    print("principal, mid-2027: under 18 %d, 65+ %d"%(pu["2027"],po["2027"]))
    print("mid-2025, estimate minus projection: under 18 %+d, 65+ %+d"%(u18[2025]-pu["2025"],o65[2025]-po["2025"]))
    print("mid-2024, latest estimate minus projection base: under 18 %+d, 65+ %+d"%(u18[2024]-pu["2024"],o65[2024]-po["2024"]))
    ann=gap.diff(); print("annual narrowing of the gap, last five years:",ann.loc[2021:].astype(int).to_dict())
    pace=ann[2025]; print("at the 2024-25 pace (%d a year): %s"%(pace,month(2025-gap[2025]/pace)))
    print("2024-25 narrowing: projected %d, estimated %d"%((po["2025"]-pu["2025"])-(po["2024"]-pu["2024"]),pace))
    # 3. nations
    print("== 3. nations")
    nat["a"]=nat["age"].map(first_int); nc=[f"population_{y}" for y in YEARS]
    nu=nat[nat.a<18].groupby("name")[nc].sum(); no=nat[nat.a>=65].groupby("name")[nc].sum(); ng=no-nu
    for n in["ENGLAND","WALES","SCOTLAND","NORTHERN IRELAND"]:
        f=[y for y in YEARS if ng.loc[n,f"population_{y}"]>0]; print(n,"first year",f[0] if f else None,"| mid-2025 under 18 %d, 65+ %d, gap %+d"%(nu.loc[n,nc[-1]],no.loc[n,nc[-1]],ng.loc[n,nc[-1]]))
    # 4. local areas
    print("== 4. local authority areas (April 2023 boundaries)")
    la["a"]=la["age"].map(first_int); k=["ladcode23","laname23","country"]
    lu=la[la.a<18].groupby(k)[nc].sum(); lo=la[la.a>=65].groupby(k)[nc].sum(); lt=la.groupby(k)[nc].sum(); ahead=lo>lu
    print("areas",len(lu)); print("ahead by year:",{y:int(ahead[f"population_{y}"].sum()) for y in YEARS})
    c=nc[-1]; w=ahead[c]
    print("by country 2025:",{x:(int(w.xs(x,level=2).sum()),len(w.xs(x,level=2))) for x in "ENSW"})
    print("share of UK population in crossed areas: 2011 %.1f%%, 2025 %.1f%%"%(100*lt[nc[0]][ahead[nc[0]]].sum()/lt[nc[0]].sum(),100*lt[c][w].sum()/lt[c].sum()))
    ratio=(lo/lu); r=ratio[c].sort_values()
    print("lowest:",[(i[1],round(x,2)) for i,x in r.head(8).items()]); print("highest:",[(i[1],round(x,2)) for i,x in r.tail(12)[::-1].items()])
    new=[i[1] for i in lu.index if ahead.loc[i,c] and not ahead.loc[i,nc[-2]]]; back=[i[1] for i in lu.index if ahead.loc[i,nc[-2]] and not ahead.loc[i,c]]
    print("crossed 2024-25:",new,"| crossed back 2024-25:",back)
    print("ahead in 2011 but not in 2025:",[i[1] for i in lu.index if ahead.loc[i,nc[0]] and not w[i]])
    flips=ahead.astype(int).diff(axis=1); print("areas that ever crossed back:",[i[1] for i in lu.index if (flips.loc[i]==-1).any()])
    gl=(lo-lu)[c]; print("closest, not yet crossed:",[(i[1],int(x)) for i,x in gl[gl<=0].sort_values(ascending=False).head(8).items()])
    nw=[i for i in lu.index if w[i] and not ahead.loc[i,nc[0]]]
    du,do=(lu[c]-lu[nc[0]]),(lo[c]-lo[nc[0]])
    print("areas that crossed since 2011:",len(nw),"| of these, under-18 count higher in 2025 than 2011:",int((du[nw]>0).sum()),"| their totals: under 18 %+d, 65+ %+d"%(du[nw].sum(),do[nw].sum()))
    print("all areas: under-18 up since 2011 in",int((du>0).sum()),"; 65+ up in",int((do>0).sum()))
    rows=pd.DataFrame({"under18_2011":lu[nc[0]],"over65_2011":lo[nc[0]],"under18_2025":lu[c],"over65_2025":lo[c],"ratio_2025":ratio[c].round(3)})
    rows["first_year_ahead"]=[next((y for y in YEARS if ahead.loc[i,f"population_{y}"]),"") for i in rows.index]
    rows.reset_index().rename(columns={"ladcode23":"code","laname23":"area"}).to_csv(os.path.join(HERE,"areas_by_year.csv"),index=False)
    for n in["Barking and Dagenham","North Norfolk"]:
        q=rows.xs(n,level=1).iloc[0]; print(n,q.to_dict())
    print("check: areas sum to UK, under 18 %s, 65+ %s"%(int(lu[c].sum())==int(u18[2025]),int(lo[c].sum())==int(o65[2025])))
    draw(u18,o65,ahead,rows,proj)

def draw(u18,o65,ahead,rows,proj):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    BLUE,ORANGE,INK,MUTE,GRID="#257de0","#f47230","#191919","#666666","#e4e4e4"
    plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,"axes.edgecolor":"#bbbbbb","text.color":INK,"axes.labelcolor":MUTE,"xtick.color":MUTE,"ytick.color":MUTE})
    def finish(fig,ax,title,sub,src,name):
        fig.text(.02,.955,title,fontsize=14.5,fontweight="bold"); fig.text(.02,.91,sub,fontsize=10.5,color=MUTE); fig.text(.02,.02,src,fontsize=8,color=MUTE)
        fig.savefig(os.path.join(OUT,name),dpi=160,facecolor="white"); plt.close(fig)
    # 1. two lines, estimates then projected changes from the latest estimate
    u,o=proj["ppp"]; py=list(range(2025,2031))
    pu=[u18[2025]+u[str(y)]-u["2025"] for y in py]; po=[o65[2025]+o[str(y)]-o["2025"] for y in py]
    fig,ax=plt.subplots(figsize=(10,6)); fig.subplots_adjust(left=.07,right=.84,top=.85,bottom=.12)
    for s,p,c,n in((u18,pu,BLUE,"Under 18"),(o65,po,ORANGE,"65 and over")):
        ax.plot(s.index,s/1e6,color=c,lw=2); ax.plot(py,[v/1e6 for v in p],color=c,lw=2,ls=(0,(2,1.5)))
        ax.text(2030.6,p[-1]/1e6,n,va="center",fontweight="bold")
    ax.axvline(2025,color="#bbbbbb",lw=1); ax.text(2024.6,6.35,"Estimates",ha="right",color=MUTE,fontsize=9); ax.text(2025.4,6.35,"Projected",color=MUTE,fontsize=9)
    ax.text(1971,u18[1971]/1e6+.25,f"{u18[1971]/1e6:.1f}m"); ax.text(1971,o65[1971]/1e6-.5,f"{o65[1971]/1e6:.1f}m")
    ax.set_ylim(6,17); ax.set_xlim(1970,2030.3); ax.grid(axis="y",color=GRID); ax.set_axisbelow(True); ax.set_ylabel("People (millions). Axis starts at 6 million")
    finish(fig,ax,"The two lines are about to cross","UK population aged under 18 and aged 65 and over, mid-1971 to mid-2030","Source: ONS mid-year estimates to mid-2025; then yearly changes from the ONS 2024-based principal projection added to the mid-2025 estimate.","chart-1-uk-lines.png")
    # 2. areas ahead by year
    n=[int(ahead[f"population_{y}"].sum()) for y in YEARS]
    fig,ax=plt.subplots(figsize=(10,5.6)); fig.subplots_adjust(left=.07,right=.97,top=.84,bottom=.13)
    ax.bar(YEARS,n,width=.72,color=ORANGE); ax.axhline(len(ahead)/2,color=INK,lw=1,ls=(0,(4,3))); ax.text(2010.5,len(ahead)/2+3,"Half of all 361 areas",fontsize=9.5)
    for y,v in zip(YEARS,n):
        if y in(2011,2018,2025): ax.text(y,v+2 if y!=2018 else v+2,str(v),ha="center",fontweight="bold")
    ax.set_xticks(YEARS); ax.set_ylim(0,215); ax.grid(axis="y",color=GRID); ax.set_axisbelow(True); ax.set_ylabel("Council areas")
    finish(fig,ax,"In 191 of 361 council areas, it has already happened","UK local authority areas with more people aged 65 and over than under 18, mid-2011 to mid-2025","Source: ONS mid-year population estimates, April 2023 boundaries.","chart-2-areas-crossed.png")
    # 3. extremes
    r=rows.reset_index(); r=r[~r.laname23.isin(["City of London","Isles of Scilly"])].assign(x=lambda d:100*d.over65_2025/d.under18_2025).sort_values("x")
    t=pd.concat([r.head(8),r.tail(8)]); 
    fig,ax=plt.subplots(figsize=(10,7)); fig.subplots_adjust(left=.22,right=.95,top=.87,bottom=.11)
    yy=[i+(1 if i>7 else 0) for i in range(16)]
    ax.barh(yy,t.x,height=.7,color=[BLUE]*8+[ORANGE]*8); ax.set_yticks(yy); ax.set_yticklabels(t.laname23,color=INK)
    for y,v in zip(yy,t.x): ax.text(v+3,y,f"{v:.0f}",va="center")
    ax.axvline(100,color=INK,lw=1,ls=(0,(4,3))); ax.text(102,8,"Equal numbers",va="center",fontsize=9.5)
    ax.set_xlim(0,265); ax.tick_params(axis="y",length=0); ax.grid(axis="x",color=GRID); ax.set_axisbelow(True); ax.set_xlabel("People aged 65 and over for every 100 under 18")
    finish(fig,ax,"Same country, opposite populations","The eight lowest and eight highest council areas, mid-2025","Source: ONS mid-year population estimates. City of London and Isles of Scilly left out because so few people live there.","chart-3-extremes.png")

if __name__=="__main__": main()
