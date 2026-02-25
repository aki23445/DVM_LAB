import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Sample data
x = list(range(0, 50))
y = [i**0.5 for i in x]  # square root curve

# Create the figure and axis
fig, ax = plt.subplots()
ax.set_xlim(0, max(x))
ax.set_ylim(0, max(y))

# Initialize an empty line
line, = ax.plot([], [], color='red', linewidth=2)

# Initialization function
def init():
    line.set_data([], [])
    return line,

# Animation function
def animate(i):
    line.set_data(x[:i], y[:i])  # show data up to frame i
    return line,

# Run the animation
ani = animation.FuncAnimation(fig, animate, init_func=init,
                              frames=len(x), interval=100, blit=True)

plt.show()
