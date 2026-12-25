t=int(input())
while t>0:
    a,b,c=list(map(int,input().split()))
    if a<b<c and b==a+1 and c==b+1:
        print("YES")
    else:
        print("NO")
    t-=1
