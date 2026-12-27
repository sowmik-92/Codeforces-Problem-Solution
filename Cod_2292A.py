t=int(input())
while t>0:
    l,a,b=list(map(int,input().split()))
    new_a=[]
    for i in range(0,23):
        new_a.append(i*a%l)
    new_a=set(new_a)

    new_b=[]
    for i in range(0,23):
        new_b.append(i*b%l)
    new_b=set(new_b)

    mx=new_a
    mn=new_b
    
    if len(new_a)>=len(new_b):
        mx=new_a
        mn=new_b
    else:
        mx=new_b
        mn=new_a
    c=0
    for i in mn:
        if i in mx:
            c+=1
    print(c)
    t-=1