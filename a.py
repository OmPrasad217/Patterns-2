print("Square/Rectangle Pattern of Stars (+):")
r = int(input("enter the number of rows:"))
c = int(input("enter the number of columns: "))

for i in range(r):
    for j in range(c):
        print("*", end="")
    print()