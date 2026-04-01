import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv(r"C:\Users\lab\Downloads\ddos_dataset_updated_traffic.csv")

# Convert to numeric and drop NaNs in relevant columns
data['packet_count'] = pd.to_numeric(data['packet_count'], errors='coerce')
data['byte_count'] = pd.to_numeric(data['byte_count'], errors='coerce')
clean_data = data.dropna(subset=['packet_count', 'byte_count'])

# Scatter plot of main data points
plt.scatter(clean_data['packet_count'], clean_data['byte_count'], color='blue', label='Data points')

# Identify outliers manually (example points far away visually)
# Let's pick the rows with extremely high or low values as outliers
outliers = clean_data[(clean_data['packet_count'] > 14000) | (clean_data['byte_count'] > 6e8)]

plt.scatter(outliers['packet_count'], outliers['byte_count'], color='red', label='Outliers')

plt.xlabel('Packet Count')
plt.ylabel('Byte Count')
plt.title('Scatter Plot of Network Traffic Data with Outliers')

plt.legend()
plt.show()