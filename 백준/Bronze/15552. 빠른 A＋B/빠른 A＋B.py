import sys
a=int(sys.stdin.readline())
x=[0]*a
y=[0]*a
for i in range(a):
    x[i],y[i]=list(map(int,sys.stdin.readline().split()))
for i in range(a):
    print(x[i]+y[i])