import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv(r"C:\Users\lab\Downloads\ddos_dataset_updated_traffic.csv")

# Convert columns to numeric
cols = ['packet_count', 'packet_count_per_second', 'byte_count', 'byte_count_per_second']
for col in cols:
    data[col] = pd.to_numeric(data[col], errors='coerce')

# Drop rows with missing values
clean_data = data[cols].dropna()

# Boxplot
plt.boxplot([clean_data[col] for col in cols])

plt.xticks([1, 2, 3, 4], cols, rotation=20)
plt.title('Box Plot of Network Traffic Data')

plt.show()