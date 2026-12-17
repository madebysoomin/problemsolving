t= int(input())
l=[]
a=[]
for i in range(t):
    x,y=input().split()
    a.append(int(x))
    l.append(y)
for j in range(t):
    for k in l[j]:
        for p in range(a[j]):
            print(k,end="")
    print()