smallest = None
for value in [1,2,3,4,5,7,99,100,0,-1]:
    if smallest is None or value < smallest:
        print(value, smallest)
        smallest = value
        print(smallest)