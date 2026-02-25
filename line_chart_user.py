import matplotlib.pyplot as plt

# ---- Take User Input ----
x = list(map(float, input("Enter X values separated by spaces: ").split()))
y = list(map(float, input("Enter Y values separated by spaces: ").split()))

# Validate input
if len(x) != len(y):
    print("Error: X and Y must have the same number of values.")
else:
    # Plotting
    plt.plot(x, y, marker='o', linestyle='-', color='b', label='User Data')

    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.title('User Defined Line Chart')

    plt.legend()
    plt.show()
