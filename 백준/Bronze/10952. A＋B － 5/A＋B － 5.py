i=0
a=[]
b=[]
n,m=map(int,input().split())
a.append(n)
b.append(m)
while a[i]!=0 or b[i]!=0:
    n,m=map(int,input().split())
    a.append(n)
    b.append(m)
    i+=1
for j in range(i):
    print(a[j]+b[j])