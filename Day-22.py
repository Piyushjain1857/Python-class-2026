import matplotlib.pyplot as plt 

x= [1,2,3,4,5]
y= [2,4,6,8,10]

plt.plot(x, y, marker='o')
plt.title("Result Analysis")
plt.xlabel("Students")
plt.ylabel("No. OF Students Passes")
plt.grid(True)
plt.show()
