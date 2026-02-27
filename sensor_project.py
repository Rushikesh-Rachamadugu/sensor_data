import pandas as pd
import matplotlib.pyplot as plt

# 1. Load CSV file
df = pd.read_csv("sensor_data.csv")

# 1a. Remove leading/trailing spaces in column names
df.columns = df.columns.str.strip()

# 2. Remove missing values
df = df.dropna()

# 3. Filter data (sensor_value > 20)
filtered_df = df[df["sensor_value"] > 16]

# 4. Plot filtered data
plt.plot(filtered_df["timestamp"], filtered_df["sensor_value"], marker='o')
plt.xlabel("Timestamp")
plt.ylabel("Sensor Value")
plt.title("Filtered Sensor Data (>16)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("sensor_plot.png")
plt.show()

# 5. Compute statistics
mean_value = filtered_df["sensor_value"].mean()
std_value = filtered_df["sensor_value"].std()
min_value = filtered_df["sensor_value"].min()
max_value = filtered_df["sensor_value"].max()

print("Mean:", mean_value)
print("Standard Deviation:", std_value)
print("Min:", min_value)
print("Max:", max_value)

# 6. Export filtered data
filtered_df.to_csv("filtered_output.csv", index=False)