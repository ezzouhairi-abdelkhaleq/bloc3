number=int(input("entre un nombre"))
res=0
print(f"table de multiplication {number}")
for i in range(1,11):
    res=number*i
    print(number,"x",i,"=",res)