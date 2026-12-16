n=[]
for i in range(10):
    a=int(input())
    b=a%42
    if b not in n:
        n.append(b)
print(len(n))