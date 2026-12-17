a,b=map(int,input().split())
l=[0]*a
for m in range(b):
    i,j,k=map(int,input().split())
    for n in range(i-1,j):
        l[n]=k
print(*l)