import matplotlib.pyplot as plt

# Original line endpoints
x1, y1 = 2, 2
x2, y2 = 6, 4

# Scaling values
tx, ty = 3, 2

# Applying scaling formula
x1_new = x1 * tx
y1_new = y1 * ty
x2_new = x2 * tx
y2_new = y2 * ty

# Plot original line
plt.plot([x1, x2], [y1, y2], 'bo-', label="Original Line")

# Plot scaled line
plt.plot([x1_new, x2_new], [y1_new, y2_new],'ro-', label="Scaling Line")

plt.title("Aditya Sopte(S040)")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.legend()
plt.grid(True)
plt.axis('equal')
plt.show()
