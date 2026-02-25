import matplotlib.pyplot as plt

# ---- Take User Input ----
data = list(map(float, input("Enter data values separated by spaces: ").split()))
bins = int(input("Enter number of bins: "))

# Plot histogram
plt.hist(data, bins=bins, color='skyblue', edgecolor='black')

plt.xlabel('Value Range')
plt.ylabel('Frequency')
plt.title('User Defined Histogram')

plt.show()
