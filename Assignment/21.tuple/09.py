t=tuple(map(int,input("Enter items: ").split()))
s=999999999
l=-999999999
total=0
for i in t:
    s=i if i<s else s
    l=i if i>l else l
    total+=i
print(s,l,total,sep="\n")