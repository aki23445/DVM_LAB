import matplotlib.pyplot as plt

# User input
labels = input("Enter labels separated by spaces: ").split()
sizes = list(map(float, input("Enter values separated by spaces: ").split()))

if len(labels) != len(sizes):
    print("Error: Number of labels and values must match.")
else:
    plt.pie(
        sizes,
        labels=labels,
        autopct='%1.1f%%',
        startangle=90
    )

    plt.title('User Defined Pie Chart')
    plt.show()
