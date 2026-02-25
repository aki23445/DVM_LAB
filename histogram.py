import matplotlib.pyplot as plt

data = [12, 15, 20, 21, 22, 23, 23, 24, 25, 25, 26, 27, 30, 32, 35, 36, 40, 42, 45]

plt.hist(data, bins=8, color='skyblue', edgecolor='black')

plt.xlabel('Value Range')
plt.ylabel('Frequency')
plt.title('Histogram Example')

plt.show()
