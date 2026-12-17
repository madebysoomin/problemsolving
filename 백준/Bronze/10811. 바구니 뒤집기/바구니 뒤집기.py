a,b=map(int,input().split())
l=[0]*(a+1)
for x in range(1,a+1):
    l[x]=x
for m in range(b):
    i,j=map(int,input().split())
    k=j+1
    l[i:k:1]=l[i:k:1][::-1]
print(*l[1:a+1:1])