import numpy as np
import matplotlib.pyplot as plt

# Our sales data
sales = np.array([
    [10, 20, 30],
    [15, 25, 35],
    [12, 18, 28],
    [22, 32, 40]
])

prices = np.array([500, 300, 100])

cities = ["Peshawar", "Islamabad", "Lahore", "Karachi"]

# Calculate revenue
revenue = sales * prices

# Calculate city-wise revenue
city_revenue = np.sum(revenue, axis=1)

# Create bar chart
bars = plt.bar(cities, city_revenue)

plt.bar_label(bars, fmt="%.0f")
plt.grid(axis="y", alpha=0.3)

# Add chart information
plt.title("City-wise Sales Revenue")
plt.xlabel("Cities")
plt.ylabel("Revenue (PKR)")

#product wise

products = ["Laptop", "Mobile", "Headphones"]

product_revenue = np.sum(revenue, axis=0)

plt.figure(figsize=(8, 5))

bars = plt.bar(products, product_revenue)

plt.bar_label(bars, fmt="%.0f")
plt.grid(axis="y", alpha=0.3)

plt.title("Product-wise Sales Revenue")
plt.xlabel("Products")
plt.ylabel("Revenue (PKR)")

#pie chart
# Third graph: Product revenue distribution

plt.figure(figsize=(7, 7))

plt.pie(
    product_revenue,
    labels=products,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Product Revenue Distribution")
plt.subplots(2, 2)

plt.show()