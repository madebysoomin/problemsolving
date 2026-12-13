a,b=map(int, input().split())
t=int(input())
b=b+t
hr=0
min=0
if b>59:
    hr=int(b/60)
    min=int(b%60)
    b=min

a=a+hr
if a>23:
    a=a%24
print(a,b)