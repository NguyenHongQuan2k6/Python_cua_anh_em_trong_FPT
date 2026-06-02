fname = input("Enter the file name:")
try:
    fhand = open(fname)
except:
    print("File cannot be openned:",fname)

count = 0
for line in fhand:
    if line.startswith("Subject: "):
        count+=1
print(f"There were {count} subject lines in {fname}")