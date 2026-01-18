initial_balance = int(input("Enter initial balance: "))

match initial_balance:
  case n if n>=100000:
    rate = 1.1
  case n if n>=80000:
    rate = 1.08
  case n if n >=60000:
    rate = 1.06
  case _:
    rate = 1.01
    

# rate =1.1 if initial_balance >= 100000 else 1.05

# if initial_balance >= 100000:
#   rate = 1.1
# elif initial_balance >= 80000:
#   rate = 1.08
# elif initial_balance >= 60000:
#   rate = 1.06
# else:
#   rate = 1.01

# rate = float(input("Enter rate: "))
print(f"Initial balance: {initial_balance:,}")
print(f"Rate: {rate:.2f}")
print(f"Balance after one year: {initial_balance * rate:,}")
print(f"Balance after two years: {initial_balance * rate ** 2:,.2f}")

# initial_balance = 10000
# initial_balance  += 1000
# initial_balance  *= 1.5
# rate = 1.1
# print(initial_balance)
# print(initial_balance * rate)
# print(initial_balance * rate ** 2)