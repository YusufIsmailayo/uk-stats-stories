import os, urllib.request
import pandas as pd, matplotlib, matplotlib.ticker
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Official data tables (OHID, published 10 December 2026). Downloaded once, then reused.
URL="https://assets.publishing.service.gov.uk/media/6b16dd26ae6f3e4b9fd52f76/childrens-substance-misuse-treatment-2025-to-2026-data-tables.ods"
HERE=os.path.dirname(os.path.abspath(__file__))
F=os.path.join(HERE,"data","childrens-substance-misuse-treatment-2025-to-2026-data-tables.ods")
OUT=os.path.join(HERE,"charts")+os.sep
os.makedirs(os.path.dirname(F),exist_ok=True); os.makedirs(OUT,exist_ok=True)
if not os.path.exists(F):
    urllib.request.urlretrieve(URL,F)
SRC="Source: OHID, Children's substance misuse treatment 2025 to 2026, data tables (NDTMS), England"
t53=pd.read_excel(F,engine="odf",sheet_name="Table_5_3",header=4)
t53=t53[t53.iloc[:,0].notna()].copy()
t53["sub"]=t53.iloc[:,0].astype(str).str.replace(r"\s*\[note \d\]","",regex=True)
t53=t53.set_index("sub")
years=sorted({c[:7] for c in t53.columns if "(number)" in c})
def num(s): return pd.Series({y:t53.loc[s,y+" (number)"] for y in years}).astype(float)
tot=num("Total"); ket=num("Ketamine")

print("== Headline check ==")
print("Official: 16,181 children in treatment 2025-26, 0.2% down from 16,212; 34% below 24,494 peak (2008-09)")
print("Rebuilt:",int(tot["2025-26"]),int(tot["2024-25"]),round((tot["2025-26"]/tot["2024-25"]-1)*100,1),"%",round((1-tot["2025-26"]/tot["2008-09"])*100,1),"% below peak",int(tot.max()),tot.idxmax())
print("Official ketamine: 1,432 in 2025-26, 512 in 2021-22, 9% share; rebuilt:",int(ket["2025-26"]),int(ket["2021-22"]),round(ket["2025-26"]/tot["2025-26"]*100,1),"%")

print("\n== F1 ketamine by year (any citation) ==")
d=pd.DataFrame({"ketamine":ket,"total":tot}); d["share_pct"]=(d.ketamine/d.total*100).round(2); d["yoy_change"]=d.ketamine.diff()
print(d.to_string())
print("ketamine peak:",int(ket.max()),ket.idxmax(),"; change 24-25 to 25-26:",int(ket["2025-26"]-ket["2024-25"]),round((ket["2025-26"]/ket["2024-25"]-1)*100,1),"%")
print("2021-22 to 2025-26 ketamine x",round(ket["2025-26"]/ket["2021-22"],2),"+%",round((ket["2025-26"]/ket["2021-22"]-1)*100,1))
pre=ket[:"2020-21"]; print("pre-2021-22 max",int(pre.max()),pre.idxmax(),"; 2025-26 is x",round(ket["2025-26"]/pre.max(),2))

print("\n== F2 overall vs ketamine 2021-22 -> 2025-26 ==")
print("total change %",round((tot["2025-26"]/tot["2021-22"]-1)*100,1),"abs",int(tot["2025-26"]-tot["2021-22"]))
print("ketamine share of the rise in children in treatment: ",int(ket["2025-26"]-ket["2021-22"]),"of",int(tot["2025-26"]-tot["2021-22"]),round((ket["2025-26"]-ket["2021-22"])/(tot["2025-26"]-tot["2021-22"])*100,1),"%")

print("\n== F3 other substances ==")
subs=[s for s in t53.index if s!="Total" and pd.notna(t53.loc[s,"2025-26 (number)"])]
r=pd.DataFrame({"n_2021_22":[t53.loc[s,"2021-22 (number)"] for s in subs],"n_2024_25":[t53.loc[s,"2024-25 (number)"] for s in subs],"n_2025_26":[t53.loc[s,"2025-26 (number)"] for s in subs]},index=subs)
r["chg"]=r.n_2025_26-r.n_2021_22; r["pct"]=(r.chg/r.n_2021_22*100).round(1)
r["rank21"]=r.n_2021_22.rank(ascending=False).astype(int); r["rank25"]=r.n_2025_26.rank(ascending=False).astype(int)
print(r.sort_values("chg",ascending=False).to_string())

print("\n== Primary citation (Table 1.3, 2025-26) ==")
t13=pd.read_excel(F,engine="odf",sheet_name="Table_1_3",header=4)
print(t13[t13.iloc[:,0].astype(str).str.startswith(("Ketamine","Cannabis","Alcohol"))].iloc[:,:5].to_string())
t52=pd.read_excel(F,engine="odf",sheet_name="Table_5_2",header=4)
k=t52[t52.iloc[:,0].astype(str).str.startswith("Ketamine")]
print("Primary ketamine by year:",{y:k[y+" (number)"].values[0] for y in years if y+" (number)" in k.columns and y>="2019-20"})
# I keep the full main-problem series as well, because Chart 1 plots it next to the any-mention line.
prim=pd.Series({y:k[y+" (number)"].values[0] for y in years if y+" (number)" in k.columns}).astype(float)
print("Primary ketamine, full series:",{y:int(v) for y,v in prim.items()})

# I split the any-mention count into children whose main problem is ketamine and children who
# named it alongside another main problem. Every child with ketamine as the main problem is also
# in the any-mention count, so the difference is the second group. These are yearly counts, not
# the same children tracked from one year to the next.
print("\n== F4 any mention vs main problem, 2024-25 -> 2025-26 ==")
for y in ["2024-25","2025-26"]:
    print(y,"any",int(ket[y]),"main",int(prim[y]),"not main",int(ket[y]-prim[y]))
print("change: any",int(ket["2025-26"]-ket["2024-25"]),"main",int(prim["2025-26"]-prim["2024-25"]),"not main",int((ket["2025-26"]-prim["2025-26"])-(ket["2024-25"]-prim["2024-25"])))

# charts
fig,ax=plt.subplots(figsize=(10,5.5))
# I draw both ketamine lines: any mention (Table 5.3) and ketamine as the main problem (Table 5.2).
ax.plot(years,ket.values,marker="o",color="#7b2d8e",label="Ketamine mentioned at all")
ax.plot(list(prim.index),prim.values,marker="o",color="#e08a2c",label="Ketamine as the main problem")
ax.set_ylim(0,1700); ax.set_title("In 2025-26, fewer children in treatment mentioned ketamine at all,\nbut more said it was their main problem",fontsize=11)
ax.set_ylabel("Children in treatment (number)"); ax.set_xlabel("Financial year")
ax.tick_params(axis="x",rotation=60); ax.yaxis.set_major_formatter(matplotlib.ticker.StrMethodFormatter("{x:,.0f}"))
ax.legend(loc="upper left",frameon=False)
for y in ["2021-22","2024-25","2025-26"]: ax.annotate(f"{int(ket[y]):,}",(y,ket[y]),textcoords="offset points",xytext=(0,8),ha="center")
for y in ["2024-25","2025-26"]: ax.annotate(f"{int(prim[y]):,}",(y,prim[y]),textcoords="offset points",xytext=(0,-16),ha="center")
fig.text(0.01,0.01,SRC,fontsize=7); fig.tight_layout(rect=(0,0.03,1,1)); fig.savefig(OUT+"chart-1-ketamine-trend.png",dpi=150); plt.close()

fig,ax=plt.subplots(figsize=(10,5.5))
sh=(ket/tot*100); ax.plot(years,sh.values,marker="o",color="#7b2d8e")
ax.set_ylim(0,10); ax.set_title("Ketamine's share of children in treatment: 4.5% in 2021-22, 8.8% in 2025-26",fontsize=11)
ax.set_ylabel("Share of all children in treatment (%)"); ax.set_xlabel("Financial year"); ax.tick_params(axis="x",rotation=60)
fig.text(0.01,0.01,SRC,fontsize=7); fig.tight_layout(rect=(0,0.03,1,1)); fig.savefig(OUT+"chart-2-ketamine-share.png",dpi=150); plt.close()

rr=r.sort_values("chg")
fig,ax=plt.subplots(figsize=(10,6.5))
cols=["#7b2d8e" if s=="Ketamine" else "#999999" for s in rr.index]
ax.barh(rr.index,rr.chg,color=cols); ax.axvline(0,color="k",lw=.8)
# I word the title as a change in children reporting, because the substance counts overlap.
ax.set_title("920 more children reported ketamine in 2025-26 than in 2021-22:\nthe fourth-largest rise, after cannabis, nicotine and alcohol",fontsize=11)
ax.set_xlabel("Change in children reporting each substance, 2021-22 to 2025-26 (number)"); ax.set_ylabel("Substance (any citation)")
fig.text(0.01,0.01,SRC+"; children may report several substances",fontsize=7); fig.tight_layout(rect=(0,0.03,1,1)); fig.savefig(OUT+"chart-3-substance-change.png",dpi=150); plt.close()
