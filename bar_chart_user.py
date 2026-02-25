import matplotlib.pyplot as plt

# User input
categories = input("Enter category names separated by spaces: ").split()
values = list(map(float, input("Enter corresponding values separated by spaces: ").split()))

if len(categories) != len(values):
    print("Error: Number of categories and values must match.")
else:
    plt.bar(categories, values, color='skyblue')

    plt.xlabel('Categories')
    plt.ylabel('Values')
    plt.title('User Defined Bar Chart')

    plt.show()
