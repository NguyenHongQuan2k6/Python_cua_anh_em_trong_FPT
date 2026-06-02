jjj = {'chuck':1,'fred':42,'jan':100}
print(list(jjj))
print(list(jjj.keys()))
print(list(jjj.values()))
print(list(jjj.items()))

for key, value in jjj.items():
    print(key, value)