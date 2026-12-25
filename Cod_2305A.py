t=int(input())
while t>0:
    adlrk=list(map(int,input().split()))
    a,d,l,r,k=adlrk[0],adlrk[1],adlrk[2],adlrk[3],adlrk[4]
    for i in range(0,k,1):
        if i==0:
            if a<l or a>r:
               a=a
            elif a>=l and a<=r:
               a=r+1
        elif i>=1:
            a=a+d
            if a>=l and a<=r:
               a=r+1
    print(a)
    t-=1
