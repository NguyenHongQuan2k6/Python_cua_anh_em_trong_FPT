found = False
print("Before", found)
for value in [1,2,3,4,5,6,7,8,9,10]:
    if value == 5:
        found = True
        print(found,value)
print(found)