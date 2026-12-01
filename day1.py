import polars as pl

day1_file = "data/day1.txt"
type(day1_file)

df = pl.read_csv(
    day1_file, 
    separator = "\t",
    has_header = False
    )
df

df.glimpse()

df = df.rename({"column_0": "x"})

top3 = df["x"].value_counts(sort = True, name = "n").head(3)
#df.group_by("x").len().sort("len", descending = True).head(3)

# .item() gets plain value out
res1 = top3.select("x").product().item()

# part 2

df.head()
df.tail()
df.schema
df.glimpse()

df.select(
    pl.col("x").mean().alias("mean_x"),
    pl.col("x").max().alias("max_x"),
    pl.col("x").median().alias("median_x")
)

(
    df["x"].value_counts(name = "n")
    .sort("n", descending = False).head(3)
).select("x").product().item()

