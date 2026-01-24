eng_members = ["Taro", "Jiro", "Saburo"]
math_members = ["Jiro", "Saburo", "Shiro"]
em = set(eng_members)
mm = set(math_members)

a = (em | mm)
b = (em & mm)
print(f"only english{em - b}")


# mem = {"taro", "jiro", "saburo", "taro"}
# mem.add("siro")
# print(len(mem))
# print("jiro" in mem)
# fmem = frozenset(mem)
# fmem.add = "goro"
# print(fmem)

# mem.remove("taro")
# print(mem)

# scores = {"math":62,"english": 91,"physics": 84}
# for n in scores.keys():
#   print(n)
# for m in scores.values():
#   print(m)
# for nm in scores.items():
#   na, sc = nm
#   print(f"subject:{na:8} score:{sc:3}")
# for na, sc in scores.items():
#   print(f"subject:{na:8} score:{sc:3}")

# print(scores)

# print(pp)
# scores["math"] = 100
# scores["japanese"] = 55
# del scores["english"]
# pp=scores.pop("math")