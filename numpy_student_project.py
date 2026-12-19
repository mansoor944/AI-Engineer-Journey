import numpy as np
import matplotlib.pyplot as plt

students = np.array([
    [80, 75, 90],
    [60, 65, 70],
    [95, 90, 98],
    [45, 55, 50],
    [85, 80, 88]
])

names = ["Ali", "Ahmed", "Sara", "Usman", "Ayesha"]

#averages

averages= np.mean(students, axis=1)
#print(averages)

for i in range(len(names)):
    print(names[i], ":", averages[i])


# Find best performer
best_index = np.argmax(averages)

print("Best performer:", names[best_index])

# Find weak student 
weak_index = np.argmin(averages)

print("Best performer:", names[weak_index])

# Calculate class average
print("Class average:", np.mean(averages))

subject_average= students[:,0].mean()

print("subject" ,subject_average)

# Visualize results
plt.bar(names, averages)
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.title("Student Performance Analysis")
plt.show()