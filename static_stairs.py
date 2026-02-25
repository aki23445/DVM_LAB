import matplotlib.pyplot as plt

# Sample data
x = [1,2,3,4,5]
y = [2,3,7,11]

# Sort data by x values (important for proper step appearance)
sorted_pairs = sorted(zip(x, y))
x_sorted, y_sorted = zip(*sorted_pairs)

# Create step (stairs) plot
plt.step(x_sorted, y_sorted, where='mid', color='blue')

# Labels and title
plt.xlabel('X-axis values')
plt.ylabel('Y-axis values')
plt.title('Static Step (Stairs) Plot')

# Show plot
plt.show()
