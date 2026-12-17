a=int(input())
l=[]
for i in range(a):
    m=input()
    l.append(m)
for j in range(a):
    print(l[j][0],l[j][len(l[j])-1],sep="")
