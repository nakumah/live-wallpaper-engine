import numpy as np
import matplotlib.pyplot as plt

# Define the start and end points of the arc
x1, y1 = 0, 0
x2, y2 = 10, 5

# Calculate the center of the circle (midpoint of the diameter)
center_x = (x1 + x2) / 2
center_y = (y1 + y2) / 2

# Calculate the radius of the circle
radius = np.sqrt((x2 - x1)**2 + (y2 - y1)**2) / 2

# Calculate the start and end angles of the arc in radians
start_angle = np.arctan2(y1 - center_y, x1 - center_x)
end_angle = np.arctan2(y2 - center_y, x2 - center_x)

# Ensure the arc is drawn in the correct direction (e.g., counter-clockwise)
if start_angle > end_angle:
    start_angle, end_angle = end_angle, start_angle

# Generate a range of angles for the arc
angles = np.linspace(start_angle, end_angle, 100)

# Calculate the x and y coordinates of the arc
arc_x = center_x + radius * np.cos(angles)
arc_y = center_y + radius * np.sin(angles)

# Create the plot
plt.figure(figsize=(8, 6))
plt.plot(arc_x, arc_y, label='Arc Path')

# Plot the start and end points
plt.scatter([x1, x2], [y1, y2], color='red', zorder=5)
plt.text(x1, y1 + 0.5, f'Start ({x1},{y1})', ha='right')
plt.text(x2, y2 + 0.5, f'End ({x2},{y2})', ha='left')

# Add labels and title
plt.title('Semi-Circular Arc from (0,0) to (10,5)')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.grid(True)
plt.axis('equal') # Ensure the circle looks like a circle
plt.legend()
plt.show()