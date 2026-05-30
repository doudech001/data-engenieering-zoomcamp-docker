import pandas as pd

# create some data
data = {
    "name": ["Alice", "Bob", "Charlie"],
    "age": [25, 30, 35],
    "salary": [50000, 60000, 70000]
}

# create dataframe
df = pd.DataFrame(data)
print("Original Data:")
print(df)
print("-" * 30)

# simple transformation
df["senior"] = df["age"] > 28
print("After transformation:")
print(df)
print("-" * 30)

# save as parquet (uses pyarrow under the hood)
df.to_parquet("output.parquet")
print("Saved to output.parquet ✅")

# read it back
df_loaded = pd.read_parquet("output.parquet")
print("Loaded from parquet:")
print(df_loaded)