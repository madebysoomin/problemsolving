a,b=map(int,input().split())
n=list(map(int,input().split()))[:a]
for j in range(a):
    if n[j]<b:
        print(n[j],end=" ")