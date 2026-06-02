for i in range(1,11):
    print("")
    for j in range(1,11):
        line = "{0} * {1:>1} = {2:>1}".format(i,j,i*j).rstrip()
        print(line)