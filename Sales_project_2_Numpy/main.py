
import numpy as np

# Sales quantities
sales = np.array([
  #laptops,mobiles,headphones
    [10, 20, 30],  # Peshawar
    [15, 25, 35],  # Islamabad
    [12, 18, 28],  # Lahore
    [22, 32, 40]   # Karachi
])

# Prices of products
prices = np.array([500, 300, 100])

# Calculate revenue
revenue = sales * prices

print("Revenue Analysis:")
print(revenue)

#city
city_revenue = np.sum(revenue, axis=1)

print("Revenue by City:", city_revenue)

#product
product_revenue = np.sum(revenue, axis=0)

print("Revenue by Product:", product_revenue)

#Highest
best_city_index = np.argmax(city_revenue)

print("Best City Index:", best_city_index)

#total revenue of all cities 
print(sum(city_revenue))

#minimum revenue by city
cities = ["Peshawar", "Islamabad", "Lahore", "Karachi"]

minimum_index = np.argmin(city_revenue)

print("Lowest revenue city:", cities[minimum_index])

#maximum revenue by product
products = ["Laptop", "Mobile", "Headphones"]

best_product_index = np.argmax(product_revenue)

print("Best product:", products[best_product_index])

#function for calculating city revenue 
    
def calculate_city_revenue(sales, prices):

    # Check the dimensions
    if sales.ndim != 2:
        raise ValueError("Sales must be a 2D array")

    # Check the number of products
    if sales.shape[1] != len(prices):
        raise ValueError("Number of prices must match products")

    # Check for negative sales
    if np.any(sales < 0):
        raise ValueError("Sales cannot be negative")

    # Check for invalid prices
    if np.any(prices <= 0):
        raise ValueError("Prices must be greater than zero")

    revenue = sales * prices

    city_revenue = np.sum(revenue, axis=1)

    return city_revenue


try:
    city_revenue = calculate_city_revenue(sales, prices)

    print("City-wise Revenue:", city_revenue)
    print("Total Revenue:", np.sum(city_revenue))

except ValueError as error:
    print("Invalid data:", error)
