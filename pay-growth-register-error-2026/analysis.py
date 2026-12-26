"""Real pay, a 0.2 point error, and whether comparing two pay measures could have caught it.

python3 analysis.py            uses the saved copy of the 15 December 2026 figures
python3 analysis.py --latest   downloads today's figures into data/ and uses those instead

ONS replaces these series every month, so the saved copy keeps the article's numbers reproducible.
"""
import os, re, sys, csv, io, time, urllib.request, urllib.error
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
SNAP = os.path.join(HERE, "pay-series-2026-12-15.csv")
OUT = os.path.join(HERE, "charts"); os.makedirs(OUT, exist_ok=True)
ONS = "https://www.ons.gov.uk"
PAY = "/employmentandlabourmarket/peopleinwork/earningsandworkinghours"
SERIES = {  # column: ONS time series page
    "awe_total_level": f"{PAY}/timeseries/kab9/lms", "awe_regular_level": f"{PAY}/timeseries/kai7/lms",
    "awe_total_growth_published": f"{PAY}/timeseries/kac3/lms", "awe_regular_growth_published": f"{PAY}/timeseries/kai9/lms",
    "real_total_growth_published": f"{PAY}/timeseries/a3ww/lms",
    "cpi_index": "/economy/inflationandpriceindices/timeseries/d7bt/mm23",
    "cpih_index": "/economy/inflationandpriceindices/timeseries/l522/mm23"}
RTI_PAGE = f"{ONS}{PAY}/datasets/realtimeinformationstatisticsreferencetableseasonallyadjusted/current"

def get(url):
    """Fetch one page, pausing between requests and waiting when ONS asks us to slow down."""
    for attempt in range(5):
        time.sleep(3)
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=120).read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or attempt == 4: raise
            wait = e.headers.get("Retry-After", ""); time.sleep(int(wait) if wait.isdigit() else 60)

def download():
    cols = {}
    for name, uri in SERIES.items():
        rows = csv.reader(io.StringIO(get(f"{ONS}/generator?format=csv&uri={uri}").decode("utf-8-sig")))
        cols[name] = {pd.Period(pd.to_datetime(r[0].title(), format="%Y %b"), "M"): float(r[1])
                      for r in rows if r and re.fullmatch(r"\d{4} [A-Z]{3}", r[0])}
    link = re.search(r'/file\?uri=[^"]+\.xlsx', get(RTI_PAGE).decode("utf-8", "ignore")).group(0)
    book = io.BytesIO(get(ONS + link))
    for name, sheet in (("rti_median", "2. Median pay (UK)"), ("rti_mean", "3. Mean pay (UK)")):
        t = pd.read_excel(book, sheet_name=sheet, header=None)
        cols[name] = {pd.Period(pd.to_datetime(str(a), format="%B %Y"), "M"): float(b)
                      for a, b in zip(t[0], t[1]) if re.fullmatch(r"[A-Z][a-z]+ \d{4}", str(a))}
    d = pd.DataFrame(cols).sort_index(); d.index.name = "month"
    return d[d.index >= "2014-07"]

if "--latest" in sys.argv:
    os.makedirs(os.path.join(HERE, "data"), exist_ok=True)
    d = download(); d.to_csv(os.path.join(HERE, "data", "pay-series-latest.csv")); print("Using figures downloaded today")
else:
    if not os.path.exists(SNAP): download().to_csv(SNAP)
    d = pd.read_csv(SNAP); d["month"] = pd.PeriodIndex(d["month"], freq="M"); d = d.set_index("month")
    print("Using the saved figures published on 15 December 2026")

def growth(s):
    """Three-month average compared with the same three months a year earlier, as ONS headlines it."""
    a = s.rolling(3).mean(); return (a / a.shift(12) - 1) * 100

UPDATE = pd.Period("2026-01", "M")           # AWE took in the affected register figures
tot, reg = growth(d.awe_total_level), growth(d.awe_regular_level)
med, mean = growth(d.rti_median), growth(d.rti_mean)
last = d.awe_total_level.last_valid_index()

print("\n== Headline check, three months to", last, "==")
print("AWE total pay growth: published", d.awe_total_growth_published[last], "rebuilt", round(tot[last], 2))
print("AWE regular pay growth: published", d.awe_regular_growth_published[last], "rebuilt", round(reg[last], 2))
for n, a, b in (("total", tot, d.awe_total_growth_published), ("regular", reg, d.awe_regular_growth_published)):
    print(f"largest difference, {n}, whole period:", round((a.round(1) - b).abs().max(), 1))
rm = d.rti_median.last_valid_index()
print("PAYE RTI median pay, single month,", rm, ": published 4.4 rebuilt", round((d.rti_median[rm] / d.rti_median[rm - 12] - 1) * 100, 2))

print("\n== F1 is pay keeping up with prices? ==")
r = d.real_total_growth_published.dropna()
print("ONS real total pay growth (CPIH), last 12:", {str(k): v for k, v in r.tail(12).items()})
neg = r[(r < 0) & (r.index < last)]
print("latest", r[last], "; previous negative reading:", neg.index[-1], neg.iloc[-1])
cpi, cpih = growth(d.cpi_index), growth(d.cpih_index)
print("CPI growth, same three months", round(cpi[last], 2), "CPIH", round(cpih[last], 2))
for n, p in (("CPI", cpi), ("CPIH", cpih)):
    real = lambda x: ((1 + x / 100) / (1 + p[last] / 100) - 1) * 100
    print(f"rebuilt real total pay, {n}: {real(tot[last]):.2f} ; with 0.2 points added to pay growth: {real(tot[last] + 0.2):.2f}")
base = d.awe_total_level.rolling(3).mean()[last - 12]
print("average weekly pay a year earlier", round(base, 2), "; 0.2% of it", round(base * 0.002, 2))

gaps = pd.DataFrame({"mean pay vs AWE total": mean - tot, "median pay vs AWE total": med - tot,
                     "median pay vs AWE regular": med - reg, "mean pay vs AWE regular": mean - reg}).dropna()
MAIN = "mean pay vs AWE total"               # closest like for like: both averages, both include bonuses
print("\n== F2 gap between PAYE RTI and AWE pay growth, percentage points ==")
print("months", len(gaps), gaps.index[0], "to", gaps.index[-1])
print(gaps.groupby(gaps.index.year).mean().round(2).to_string())
pre = gaps[gaps.index < UPDATE]
print("before January 2026: lowest\n", pre.min().round(2).to_string(), "\nhighest\n", pre.max().round(2).to_string(), "\nstandard deviation\n", pre.std().round(2).to_string())
nc = pre[(pre.index < "2020-03") | (pre.index > "2022-06")]
print("standard deviation without March 2020 to June 2022\n", nc.std().round(2).to_string())

print("\n== F3 the obvious alarm: gap away from its previous 12-month average, 3 months running, same direction ==")
def alarms(s, tol, base=12):
    b = s.shift(1).rolling(base).mean(); out = {}
    for sign in (1, -1):
        n = 0
        for k, v in ((s - b) * sign > tol).items():
            n = n + 1 if v else 0
            if n == 3: out[k] = "above" if sign == 1 else "below"
    return dict(sorted(out.items()))
for c in gaps:
    for tol in (0.2, 0.5, 0.75, 1.0, 1.25):
        a = alarms(gaps[c], tol)
        b4 = {str(k): v for k, v in a.items() if k < UPDATE}; now = {str(k): v for k, v in a.items() if k >= UPDATE}
        print(f"{c} | tolerance {tol} | before 2026: {len(b4)} | 2026: {now}")
        if c == MAIN and tol == 0.5:
            print("   dates:", b4); print("   outside March 2020 to June 2022:", len([k for k in b4 if not "2020-03" <= k <= "2022-06"]))
testable = len(pre) - 12
print("months tested before 2026:", testable)

print("\n== F4 plant an error of known size and see how often the alarm goes off within 10 months ==")
def plant(s, start, size):
    t = s.copy()
    for i in range(12):                      # a step in the level lasts 12 months in annual growth
        if start + i in t.index: t[start + i] += size * min(1, (i + 1) / 3)
    return t
SIZES = (0, 0.2, 0.5, 1.0, 1.5, 2.0); power = {}
for c in gaps:
    s = pre[c]; starts = [k for k in s.index if k >= s.index[12] and k + 9 <= s.index[-1]]
    for tol in (0.5, 0.75, 1.0):
        res = []
        for size in SIZES:
            hit = sum(any(v == "above" and k <= q <= k + 9 for q, v in alarms(plant(s, k, size), tol).items()) for k in starts)
            res.append(hit / len(starts) * 100)
        power[c, tol] = res
        print(f"{c} | tolerance {tol} | {len(starts)} start months |", {z: f"{p:.0f}%" for z, p in zip(SIZES, res)})

T = pd.DataFrame(power, index=SIZES).T        # 12 versions: 4 pairs of measures x 3 tolerances
print("all 12 versions, lowest / average / highest % of start months with an alarm")
for z in SIZES: print(f"  planted {z}: {T[z].min():.0f} / {T[z].mean():.0f} / {T[z].max():.0f}")
print("  extra alarms from a 0.2 error, points: lowest", round((T[0.2] - T[0]).min()), "average", round((T[0.2] - T[0]).mean()), "highest", round((T[0.2] - T[0]).max()))

print("\n== F5 the same fault, upstream and downstream (ONS and HMRC statement, 15 December 2026) ==")
small, large, effect = 3.2, -0.6, 0.2
print("change in register employment, January 2026 against December 2025: under 20 employees", small, "larger", large, "apart by", round(small - large, 1))
print("effect on pay growth", effect, "; ratio", round((small - large) / effect))

# ---- charts ----
SRC = "Source: ONS, Average weekly earnings and PAYE Real Time Information, published 15 December 2026"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
def save(fig, name, src=SRC):
    fig.text(0.01, 0.01, src, fontsize=7.5, color="#555"); fig.tight_layout(rect=(0, 0.035, 1, 1))
    fig.savefig(os.path.join(OUT, name), dpi=150); plt.close(fig)
BLUE, ORANGE, GREY = "#1f5f8b", "#d9742b", "#9a9a9a"

rr = r[r.index >= "2022-01"]
fig, ax = plt.subplots(figsize=(10, 5.5)); x = rr.index.to_timestamp()
ax.bar(x, rr, width=22, color=[ORANGE if v < 0 else BLUE for v in rr]); ax.axhline(0, color="k", lw=.8)
ax.annotate(f"August to October 2026: {r[last]}%\nPossible error: around 0.2 points", (x[-1], r[last]), xytext=(x[-1], -1.6), ha="right",
            arrowprops=dict(arrowstyle="-", color="#555"))
ax.set_title("Pay fell behind prices in autumn 2026, by less than the possible error", loc="left", fontsize=12.5)
ax.set_ylabel("Real total pay growth on a year earlier (%)"); ax.set_xlabel("Last month of each three-month period")
save(fig, "chart-1-real-pay.png", "Source: ONS, real average weekly earnings, total pay, adjusted by CPIH (series A3WW), Great Britain, published 15 December 2026")

g = gaps[MAIN]; x = g.index.to_timestamp()
fig, ax = plt.subplots(figsize=(10, 5.5))
ax.axvspan(UPDATE.to_timestamp(), x[-1] + pd.Timedelta(days=20), color=ORANGE, alpha=.13, lw=0)
ax.plot(x, g, color=BLUE, lw=2); ax.axhline(0, color="k", lw=.8)
ax.text(UPDATE.to_timestamp() - pd.Timedelta(days=20), 1.75, "2026: affected\nregister figures in use", ha="right", va="top", color="#a5521a")
bx = pd.Timestamp("2015-10-01"); ax.plot([bx, bx], [1.3, 1.5], color=ORANGE, lw=6, solid_capstyle="butt")
ax.text(bx + pd.Timedelta(days=60), 1.4, "size of the possible error: 0.2 points", va="center")
ax.set_title("Before 2026, the gap between the two pay measures had already swung between -2.0 and +1.7 points", loc="left", fontsize=12.5)
ax.set_ylabel("PAYE mean pay growth minus AWE\ntotal pay growth (percentage points)"); ax.set_xlabel("Last month of each three-month period")
save(fig, "chart-2-gap.png")

fig, ax = plt.subplots(figsize=(10, 5.5)); names = ["No error" if z == 0 else f"{z:g}" for z in SIZES]
bars = ax.bar(names, T.mean(), color=[GREY, ORANGE] + [BLUE] * 4, width=.6, alpha=.85)
for n, z in zip(names, SIZES): ax.scatter([n] * len(T), T[z], s=16, color="#222", alpha=.55, zorder=3)
for n, v in zip(names, T.mean()): ax.annotate(f"{v:.0f}%", (n, 3), ha="center", color="white", fontweight="bold")
ax.set_ylim(0, 105); ax.set_title("The alarm often rings with no error planted, and only a little more often with a 0.2 point one", loc="left", fontsize=12)
ax.set_ylabel("Start months where the alarm\nwent off within 10 months (%)"); ax.set_xlabel("Size of the planted error (percentage points). Bars: average of 12 versions of the alarm. Dots: each version")
save(fig, "chart-3-alarm-test.png", SRC + "; author's simulation on figures to December 2025")
