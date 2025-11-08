n=5
for i in range(n):
    for j in range(n):
        if i==n-1 or j==n-1\
        or i==1 and j==3 or i==2 and j==2 or i==3 and j==1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
