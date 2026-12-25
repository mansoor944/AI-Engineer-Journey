import numpy as np
import matplotlib.pyplot as plt

# Sales data
sales = np.array([
    [10, 20, 30],
    [15, 25, 35],
    [12, 18, 28],
    [22, 32, 40]
])

prices = np.array([500, 300, 100])

cities = ["Peshawar", "Islamabad", "Lahore", "Karachi"]
products = ["Laptop", "Mobile", "Headphones"]

# Calculate revenue
revenue = sales * prices

city_revenue = np.sum(revenue, axis=1)
product_revenue = np.sum(revenue, axis=0)

# KPI calculations

total_revenue = np.sum(city_revenue)

best_city_index = np.argmax(city_revenue)
best_city = cities[best_city_index]

best_product_index = np.argmax(product_revenue)
best_product = products[best_product_index]

# Create dashboard with 3 graph areas
fig, axes = plt.subplots(1, 3, figsize=(16, 5))

fig.suptitle(
    "Sales Analysis Dashboard",
    fontsize=18,
    fontweight="bold",
    y=0.98
)

fig.text(
    0.5, 0.88,
    f"Total Revenue: PKR {total_revenue:,}  |  Best City: {best_city}  |  Best Product: {best_product}",
    ha="center",
    fontsize=12,
    fontweight="bold"
)

# Graph 1: City-wise revenue
bars1 = axes[0].bar(cities, city_revenue)
axes[0].set_title("City-wise Revenue")
axes[0].set_xlabel("Cities")
axes[0].set_ylabel("Revenue (PKR)")
axes[0].bar_label(bars1, fmt="%.0f")
axes[0].grid(axis="y", alpha=0.3)

# Graph 2: Product-wise revenue
bars2 = axes[1].bar(products, product_revenue)
axes[1].set_title("Product-wise Revenue")
axes[1].set_xlabel("Products")
axes[1].set_ylabel("Revenue (PKR)")
axes[1].bar_label(bars2, fmt="%.0f")
axes[1].grid(axis="y", alpha=0.3)

# Graph 3: Product revenue distribution
axes[2].pie(
    product_revenue,
    labels=products,
    autopct="%1.1f%%",
    startangle=90
)
axes[2].set_title("Revenue Distribution")

# Main dashboard title
fig.suptitle("Sales Analysis Dashboard", fontsize=16)

# Adjust spacing
plt.tight_layout(rect=[0, 0, 1, 0.80])

# Display dashboard
plt.show()