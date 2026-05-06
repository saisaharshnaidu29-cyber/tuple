nums = (146846377364950272647, 135275591263984, 1336725313571, 13613151751)

d = {i: nums[i] for i in range(len(nums))}

product = 1
for k in d:          
    product = product * d[k]

print("Product =", product)