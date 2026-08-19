rows = int(input("Please Enter the total Number of Rows :"))
print("Diagonal Triangle")
for i in range(1,rows +1):
    for j in range(1, i+1):
        if i ==j:
            print('*', end = '')
        else:
            print('#', end = '')
        print()