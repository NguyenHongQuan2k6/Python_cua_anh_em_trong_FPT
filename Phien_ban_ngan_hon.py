c = {'a':10,'b':1,'c':22}
print(sorted([(k,v) for (v,k) in c.items()]))