import matplotlib.pyplot as plt
import math

# Original line
x1, y1 = 2, 2
x2, y2 = 6, 4

# Rotation angle
theta = 45
rad = math.radians(theta)

# Rotation formulas
x1_new = x1 * math.cos(rad) - y1 * math.sin(rad)
y1_new = x1 * math.sin(rad) + y1 * math.cos(rad)

x2_new = x2 * math.cos(rad) - y2 * math.sin(rad)
y2_new = x2 * math.sin(rad) + y2 * math.cos(rad)

# Plot original line
plt.plot([x1, x2], [y1, y2], 'bo-', label="Original Line")

# Plot rotated line
plt.plot([x1_new, x2_new], [y1_new, y2_new],'ro-', label="Rotated Line")

plt.title("Aditya Sopte (S040)")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.legend()
plt.grid(True)
plt.axis('equal')
plt.show()
