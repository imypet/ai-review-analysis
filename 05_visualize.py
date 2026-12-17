"""生成报告用图"""
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

os.makedirs("figures", exist_ok=True)

from ast import literal_eval

df = pd.read_csv("reviews_tagged.csv")
if isinstance(df["themes"].iloc[0], str):
    df["themes"] = df["themes"].apply(literal_eval)

exploded = df.explode("themes").dropna(subset=["themes"])
neg_df = df[df["is_negative"]]
neg = exploded[exploded["is_negative"]]
neg_total = len(neg_df)

CAT_ORDER = ["CN Education", "AI Writing", "AI Assistant", "AI Image",
             "CN Content", "AI Translation", "AI Companion"]

# ---------- 图 1：各品类负评率 ----------
cat = (df.groupby("category")
       .agg(n=("score", "size"),
            avg=("score", "mean"),
            neg=("is_negative", "mean"))
       .reset_index())
cat["neg_pct"] = (cat["neg"] * 100).round(1)
cat["avg"] = cat["avg"].round(2)
cat = cat.sort_values("neg_pct")

fig1 = px.bar(cat, x="neg_pct", y="category", orientation="h",
              text="neg_pct",
              color="neg_pct", color_continuous_scale="Reds",
              title="Share of 1–2 star reviews by category")
fig1.update_traces(texttemplate="%{text}%", textposition="outside")
fig1.update_layout(template="plotly_white", height=500,
                   xaxis_title="% negative reviews", yaxis_title="",
                   coloraxis_showscale=False, xaxis_range=[0, 70])
fig1.write_html("figures/fig1_neg_by_cat.html")
fig1.write_image("figures/fig1_neg_by_cat.png", width=1200, height=600, scale=2)

# ---------- 图 2：差评主题 TOP 14 ----------
vc = neg["themes"].value_counts()
pct = (vc / neg_total * 100).round(1)
theme_df = pd.DataFrame({"theme": vc.index, "count": vc.values, "pct": pct.values})
theme_df = theme_df.sort_values("pct")

fig2 = px.bar(theme_df, x="pct", y="theme", orientation="h", text="pct",
              title="Complaint themes in negative reviews (% of all 1–2 star reviews)")
fig2.update_traces(texttemplate="%{text}%", textposition="outside")
fig2.update_layout(template="plotly_white", height=650,
                   xaxis_title="% of negative reviews", yaxis_title="",
                   xaxis_range=[0, 30])
fig2.write_html("figures/fig2_themes.html")
fig2.write_image("figures/fig2_themes.png", width=1200, height=750, scale=2)

# ---------- 图 3：品类 × 主题热力图（核心图）----------
cross = neg.groupby(["category", "themes"]).size().unstack(fill_value=0)
neg_by_cat = neg_df.groupby("category").size()
cross_pct = (cross.div(neg_by_cat, axis=0) * 100).round(1)
cross_pct = cross_pct.reindex(CAT_ORDER)
top_themes = vc.head(10).index.tolist()
cross_pct = cross_pct[top_themes]

fig3 = px.imshow(cross_pct, aspect="auto", text_auto=".0f",
                 color_continuous_scale="YlOrRd",
                 labels=dict(x="Complaint theme", y="", color="% of neg"))
fig3.update_layout(template="plotly_white", height=600,
                   title="Which category complains about what (% of negative reviews)")
fig3.write_html("figures/fig3_heatmap.html")
fig3.write_image("figures/fig3_heatmap.png", width=1500, height=700, scale=2)

# ---------- 图 4：Update & Regression 月度趋势 ----------
upd = exploded[exploded["themes"] == "Update & Regression"].copy()
upd["month"] = pd.to_datetime(upd["date"]).dt.to_period("M").astype(str)

trend = upd.groupby(["month", "category"]).size().reset_index(name="count")
trend = trend[trend["month"] >= "2026-01"]

fig4 = px.line(trend, x="month", y="count", color="category", markers=True,
               title="'Update ruined it' complaints over time")
fig4.update_layout(template="plotly_white", height=550,
                   xaxis_title="", yaxis_title="Number of complaints")
fig4.write_html("figures/fig4_update_trend.html")
fig4.write_image("figures/fig4_update_trend.png", width=1300, height=650, scale=2)
# ---------- 图 5：差评词云 ----------
from wordcloud import WordCloud
import matplotlib.pyplot as plt

text = " ".join(neg["text_lower"].dropna().astype(str).tolist())
STOP = set("""the a an and or but to of in for on with is are was were be been it this that my me
i you your we they he she not no so if at as by from have has had do does did can could would
should will just too very really app apps get got make made use used using one two all any more
most other some such only own same than then there their out up down about into over after before
again also even still back where when what which who how why now like don't can't it's i'm""".split())

wc = WordCloud(width=1600, height=900, background_color="white",
               stopwords=STOP, max_words=120, colormap="Reds",
               collocations=False).generate(text)
plt.figure(figsize=(16, 9))
plt.imshow(wc, interpolation="bilinear")
plt.axis("off")
plt.tight_layout()
plt.savefig("figures/fig5_wordcloud.png", dpi=150, bbox_inches="tight")
plt.close()

print("五张图已生成到 figures/ 目录")
print("\n各品类负评率:")
print(cat[["category", "n", "avg", "neg_pct"]].sort_values("neg_pct", ascending=False).to_string(index=False))
