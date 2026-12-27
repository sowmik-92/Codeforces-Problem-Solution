n,m,a=list(map(int,input().split()))
s1=n/a
s2=m/a
total=0
if s1.is_integer() and s2.is_integer():
    total=int(s1*s2)
else:
    if s1.is_integer()==False and s2.is_integer():
        s1=int(s1)+1
        total=int(s1*s2)
    elif s2.is_integer()==False and s1.is_integer():
        s2=int(s2)+1
        total=int(s1*s2)
    elif s1.is_integer()==False and s2.is_integer()==False:
        s1=int(s1)+1
        s2=int(s2)+1
        total=int(s1*s2)
print(total)