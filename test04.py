data = [
    ("2026-01-24", "python", 45),
    ("2026-01-24", "english", 30),
    ("2026-01-25", "python", 60),
]

# 科目ごとの合計
result = {}

for _, subject, minutes in data:
    result.setdefault(subject, 0)
    result[subject] += minutes

for k, v in result.items():
    print(f"{k}: {v}")



data = [
    ("2026-01-24", "python", 45),
    ("2026-01-24", "english", 30),
    ("2026-01-25", "python", 60),
]

# ① 科目ごとの合計時間
Su = [su for da, su, sc in data]
Sus = list(set(Su))
# print(Sus)
sca=0
for i in Sus:
  for _, su, sc in data:
    if su == i :
      sca += sc
  print(f"{i}:{sca}")


  
#   print(type(daa))
# print(type(da))
  # print(type(sc))
  # daa.add=(da)
  # print(daa)

# ② 日付ごとの合計時間
Da = [da for da, su, sc in data]
Sut = list(set(Da))
scb=0
for i in Sut:
  for da, _, sc in data:
    if da == i :
      scb += sc
  print(f"{i}:{scb}")



# for statument

# for i in range(24,11,-2):
#   print("Hello World No{}".format(i))
 
# initial_balance = int(input("Enter the initial balance "))
# rate =float(input("Enter the interest rate "))
# years = int(input("Enter the number of years"))

# for j in range(3):
#   for i in range(years):
#     print(f"year:{i+1} {initial_balance * rate ** (i+1):,.2f}")
#   initial_balance += 10000
