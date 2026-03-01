print("CityWorth – Is This City Worth It For Me?")

# Backend Data (Stored Data)
cities = {
    "Mumbai": {"rent": 25000, "food": 8000, "transport": 5000, "index": 160},
    "Pune": {"rent": 15000, "food": 6000, "transport": 3000, "index": 100},
    "Bangalore": {"rent": 20000, "food": 7000, "transport": 4000, "index": 130}
}

# INPUT SECTION
city = input("Enter city (Mumbai/Pune/Bangalore): ")
salary = float(input("Enter your monthly salary: "))
lifestyle = input("Lifestyle (Basic/Moderate/Premium): ")
housing = input("Housing (Shared/1BHK/Family): ")

# Lifestyle ratings
safety = int(input("Rate Safety (1-5): "))
pollution = int(input("Rate Pollution (1-5): "))
social = int(input("Rate Social Life (1-5): "))


# PROCESSING SECTION

# Step 1: Get base data
rent = cities[city]["rent"]
food = cities[city]["food"]
transport = cities[city]["transport"]
cost_index = cities[city]["index"]

# Step 2: Adjust cost (Lifestyle)
if lifestyle == "Basic":
    factor = 0.8
elif lifestyle == "Premium":
    factor = 1.3
else:
    factor = 1

# Step 3: Adjust rent (Housing)
if housing == "Shared":
    rent *= 0.7
elif housing == "Family":
    rent *= 1.5

# Step 4: Total Expenses
total_expenses = rent + food + transport

# Step 5: Disposable Income
income_left = salary - total_expenses

# Step 6: Savings %
savings = (income_left / salary) * 100

# Step 7: RPP
rpp = income_left / cost_index

# Step 8: Lifestyle Score
avg_rating = (safety + pollution + social) / 3
lifestyle_score = avg_rating * 20

# Step 9: Final Score (Average Method)
final_score = (savings + rpp + lifestyle_score) / 3


# OUTPUT SECTION

print("----- RESULT -----")
print("Total Expenses:", round(total_expenses, 2))
print("Money Left:", round(income_left, 2))
print("Savings %:", round(savings, 2))
print("RPP:", round(rpp, 2))
print("Lifestyle Score:", round(lifestyle_score, 2))
print("Final Score:", round(final_score, 2))

# Recommendation
if final_score > 70:
    print("This city is WORTH living in for you!")
elif final_score >= 50:
    print("This city is manageable, but think carefully")
else:
    print("This city is NOT worth it for you")
