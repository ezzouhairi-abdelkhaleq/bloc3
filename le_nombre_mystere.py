import random
counter=0
value=random.randint(0,100)
while True:
    nombre=int(input("entre un nombre : "))
    counter+=1
    if value !=nombre:
        if value>nombre:
            print(f'le nombre est petit')
        else:
            print(f"le nombre est grand")
    else :
        break

print(f'le nombre est  vrai , trouve en {counter} essais')


