import networkx as nx
import matplotlib.pyplot as plt

# Ask user for number of vertices
n = int(input("Enter number of vertices (must be > 3): "))

if n <= 3:
    print("Number of vertices must be greater than 3.")
else:
    # Create a complete graph with n vertices
    G = nx.complete_graph(n)

    # Draw the graph
    pos = nx.spring_layout(G)  # layout for visualization
    nx.draw(G, pos, with_labels=True, node_color='lightblue',
            node_size=800, font_size=12, edge_color='gray')

    plt.title(f"Complete Graph with {n} vertices")
    plt.show()
