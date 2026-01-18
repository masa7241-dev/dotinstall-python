# command = None
# while command != 0:
# while 1 == 1:
while True:
  command = int(input("Select 1,2,3(0: Exit)"))
  match command:
    case 1:
      print(f"Number:{command}")
    case 2:
      print(f"Number:{command}")
    case 3:
      print(f"Number:{command}")
    case 0:
      break
      # pass
      # exit
    case _:
      print("Invaild command, try again")
      continue
  print("Menu processed correctly")
