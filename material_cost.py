import matplotlib.pyplot as plt
material = ["HDPE SDR 11", "HDPE SDR 17", "PVC Sch40", "Carbon Steel"]
cost= [450, 320, 280, 800]
plt.bar(material, cost, color=["blue", "skyblue", "green", "gray"])
plt.grid(True)
plt.title ("Pipe Material Cost Comparison", fontweight= "bold", color="red")
plt.ylabel("Cost(Php/meter)", fontweight= "bold", color="magenta")

plt.show()