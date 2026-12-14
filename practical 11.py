import matplotlib.pyplot as plt 
#original line endpoints 
x1,y1=2,2 
x2,y2=6,4 
#shear factor values 
tx,ty=3,2 
#applying shearing formula 
shx=1.0 
x1_new = x1+shx*y1 
y1_new = y1 
x2_new = x2+shx*y2 
y2_new = y2 
#plot original line 
plt.plot([x1,x2],[y1,y2],'bo-',label="original line") 
#plot shearing line 
plt.plot([x1_new,x2_new],[y1_new,y2_new],'ro-',label="shearing line")
plt.title("Aditya Sopte(S040)") 
plt.legend() 
plt.grid(True) 
plt.show()
