hairstyles = ["bouffant", "pixie", "dreadlocks", "crew", "bowl", "bob", "mohawk", "flattop"]

prices = [30, 25, 40, 20, 20, 35, 50, 35]

last_week = [2, 3, 5, 8, 4, 4, 6, 2]


# Calculate the average haircut price.
total_price = 0

for price in prices:
    total_price += price

average_price = total_price / len(prices)

print("Average Haircut Price:", average_price)

# Apply a £5 discount to each haircut.
new_prices = [price - 5 for price in prices]
print("Discounted Prices:", new_prices)

# Calculate total weekly revenue using the original prices.
total_revenue = 0

for i in range(len(hairstyles)):
    total_revenue += prices[i] * last_week[i]

print("Total Weekly Revenue:", total_revenue)

# Calculate average revenue per day over seven days.
avg_daily_revenue = total_revenue / 7
print("Average Daily Revenue:", avg_daily_revenue)

# Find hairstyles costing less than £30 after the discount.
cuts_under_30 = [
    hairstyles[i]
    for i in range(len(new_prices))
    if new_prices[i] < 30
]

print("Haircuts Under £30 After Discount:", cuts_under_30)
