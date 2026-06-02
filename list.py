print([1, 24, 76])
print(['red', 'yellow', 'blue'])
print(['red', 24, 98.6])
print([1, [5, 6], 7])
print([])  # List rỗng

print(range(4))
friends = ['joseph','glenn','sally']
print(range(len(friends)))
for i in range(len(friends)):
    print("Happy new year:",friends[i])

a = [1,2,3]
b = [4,5,6]
c = a + b
print(c)

stuff = list()
stuff.append("book")
stuff.append("skibidi")
print(stuff)

a = [1,2,3,4]
print(sum(a)/len(a))

value = 0
count = 0
try:
    skibidi = list(map(float,input("Enter the value: ").split()))
except:
    print("Try again please. There is something wrong")
if skibidi:
    for i in skibidi:
        count += 1
        value += i
    print("average:", value/count)
else:
    print("No valid input")
# 
abc = 'with three words'
stuff = abc.split()
print(stuff)
