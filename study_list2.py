pr=[100,200,150,400,1200,800]

pt=[ppr*1.05 for ppr in pr if ppr!=200]
print(pt)


# pt=[]
# for ppr in pr:
#   if ppr!=200 :pt.append(ppr*1.05)
# print(pt)

# pt=[ppr*1.05 for ppr in pr]
#
# pt=[]
# for ind,ppr in enumerate(pr):
#   print(f"indexNo:{ind} Price:{ppr*1.05:.2f}")
#   pt.append(ppr*1.05)

#  for ppr in pr:
#   print(ppr*1.05)

# nums=[0,1,2,3,4,5,6,7,8,9]

# # s_list= nums[2:5]
# s_list= nums[2:8:2]
# s2_list=nums[2:8:-2]
# s3_list=nums[::-1]

# print(nums)
# print(s_list)
# print(s2_list)
# print(s3_list)

# # nums[2:5]=[200,300,400,500,600]
# # nums[8:9]=[]