nums=[2,3,1,7,9]

for x in range(4):
    small = nums[0]
    if nums[x] < small:
        small=nums[x]

print(small)
