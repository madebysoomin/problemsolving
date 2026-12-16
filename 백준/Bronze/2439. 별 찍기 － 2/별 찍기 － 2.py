import sys
a=int(sys.stdin.readline())
for i in range(1,a+1):
    for y in range(a,i,-1):
        print(" ",end="")
    for j in range(1,i+1):
        print("*",end="")
    print("")