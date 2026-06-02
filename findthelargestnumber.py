largest_number = -1
print("before",largest_number)

for number in [9,53,64,1,5,7]:
    if number > largest_number:
        print(number, largest_number)
        largest_number = number

print("after",largest_number)