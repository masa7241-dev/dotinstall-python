# for statument

# for i in range(24,11,-2):
#   print("Hello World No{}".format(i))
 
initial_balance = int(input("Enter the initial balance "))
rate =float(input("Enter the interest rate "))
years = int(input("Enter the number of years"))

for j in range(3):
  for i in range(years):
    print(f"year:{i+1} {initial_balance * rate ** (i+1):,.2f}")
  initial_balance += 10000
