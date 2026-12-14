import matplotlib.pyplot as plt 
import math 
# Original Line 
x, y = 2, 1 
# Scaling factors 
sx, sy = 3, 2 
x1 = x * sx 
y1 = y * sy 
# Rotation angle 
theta = 45 
rad = math.radians(theta) 
x2= x1 * math.cos(rad) - y1 * math.sin(rad) 
y2 = x1 * math.sin(rad) + y1 * math.cos(rad) 
# Translation values 
tx, ty = 4,3 
x3 = x2 + tx 
y3 = y2 + ty
# Original line 
plt.plot([x1, x2], [y1, y2], 'bo-', label="Original Line") 
# Composite Transformations line 
plt.plot([x2,x3], [y2,y3], 'ro-', label="Composite Line") 
plt.title("Aditya Sopte(S040)") 
plt.legend() 
plt.grid(True) 
plt.show() 
