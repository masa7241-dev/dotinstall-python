# import sys
# print("file name:",sys.argv[0])
# print("argument:",sys.argv)

# signal = sys.argv[1]
signal = input("What color is the signal?")

match signal:
  case "red":
    print("Stop!")
  case "yellow":
    print("Slow down")
  case "blue":
    print("GO!")
  case _:
    print("Invalid signal color")
  

# if signal =="red":
#   print("Stop!")
# elif signal == "yellow":
#   print("Slow down")
# elif signal == "blue":
#   print("GO!")
# else: print("Invalid signal color")

# E_score = int(input("英語の点数を入力してください: "))
# M_score = int(input("数学の点数を入力してください: "))

# if E_score == 100 and M_score == 100:
#   print("Oh my god!!")
# else:print("NG!")

# print("End of program")
