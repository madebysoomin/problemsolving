h,m=input().split()
h=int(h)
m=int(m)

if m<45:
    if h<1:
        print("23 %d"% (m+15))
    else: print("%d %d"%(h-1,m+15))
else: print("%d %d"%(h,m-45))