"""清洗评论数据"""
import pandas as pd
import re

df = pd.read_csv("reviews_raw.csv")
print("原始:", df.shape)

# 1. 去掉空评论
df = df.dropna(subset=["content"])
df = df[df["content"].astype(str).str.strip().str.len() > 5]
print("去空后:", df.shape)

# 2. 去重（同一应用下相同内容）
df = df.drop_duplicates(subset=["app", "content"])
print("去重后:", df.shape)

# 3. 只保留英文评论（分析海外市场）
def is_english(s):
    if not isinstance(s, str):
        return False
    letters = re.findall(r"[a-zA-Z]", s)
    return len(letters) / max(len(s), 1) > 0.5

df = df[df["content"].apply(is_english)]
print("英文后:", df.shape)

# 4. 只保留近 12 个月
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df = df.dropna(subset=["date"])
cutoff = df["date"].max() - pd.Timedelta(days=365)
df = df[df["date"] >= cutoff]
print("近12月后:", df.shape)
print("时间范围:", df["date"].min().date(), "→", df["date"].max().date())

# 5. 派生字段
df["is_negative"] = df["score"] <= 2
df["is_positive"] = df["score"] >= 4
df["text_lower"] = df["content"].str.lower()
df["length"] = df["content"].str.len()

df.to_csv("reviews_clean.csv", index=False, encoding="utf-8-sig")

print("\n=== 星级分布 ===")
print(df["score"].value_counts().sort_index().to_string())

print("\n=== 各品类平均分 ===")
cat_stats = (df.groupby("category")
             .agg(n=("score", "size"),
                  avg_score=("score", "mean"),
                  neg_pct=("is_negative", "mean"))
             .round(3))
cat_stats["neg_pct"] = (cat_stats["neg_pct"] * 100).round(1)
print(cat_stats.sort_values("avg_score", ascending=False).to_string())

print("\n=== 各应用清洗后条数（少于 300 的要留意）===")
print(df["app"].value_counts().to_string())

print(f"\n最终样本: {len(df)} 条")