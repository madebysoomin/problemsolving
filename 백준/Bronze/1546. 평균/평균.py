a=int(input())
l=[0]*a
l=list(map(int,input().split()))
m=max(l)
for x in range(a):
    l[x]=l[x]/m*100
print(sum(l)/len(l))