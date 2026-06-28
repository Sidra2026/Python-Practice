l1=(53,85,41,39,89)
maximum=l1[0]
minimum=l1[0]
for x in range(len(l1)):
    if l1[x]>maximum:
        maximum=l1[x]
    if l1[x]<minimum:
        minimum=l1[x]
    else:
        continue
print("maximum is",maximum)
print("minimum is",minimum)
sum=sum(l1)
average=sum/len(l1)
print("sum =", sum)
print("average =",average)
