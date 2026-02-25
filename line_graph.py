import matplotlib.pyplot as plt

x = [0, 1, 2, 3, 4, 5]
y = [0, 2, 4, 6, 8, 10]

plt.plot(x, y, marker='o', linestyle='-', color='green', label='y = 2x')

plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Line Graph')

plt.grid(True)
plt.legend()

plt.show()
