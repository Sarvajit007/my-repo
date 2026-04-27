nums = [1,1,2,2,3,4,4]

new = []

for i in nums:
    if i not in new:
        new.append(i)

print(new)
print("Length =", len(new))