t=int(input())
a=[0]*t
b=[0]*t
for i in range(t):
    a[i],b[i]=list(map(int,input().split()))  
for j in range(t):
    print(a[j]+b[j])   