
nums = [1, 2, 3, 2, 4, 2, 5]
value = 2

new_list = []

for i in nums:
    if i != value:
        new_list.append(i)

print("Updated List:", new_list)
print("Updated Length:", len(new_list))