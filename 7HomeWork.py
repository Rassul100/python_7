#Первое задание
a = int(input("Введите число1: "))
b = int(input("Введите число2: "))


def nome(a,b):
    if a<b:
        summa(a,b)
    elif a>b:
        summa(b,a)
    else:
        print ("оба числа одинаковые")
        
        
def summa(summA,summB):
    rez=0
    while summA<=summB:
        rez+= summA
        summA+=1
    print(rez) 

nome(a,b)

#Второе задание    
def family_my (Name, Fam):
    print("Привет", Name, Fam)
    
family_my("Rassul", "Sadirov")

#Третье задание
def perimetr ():
    a=int(input('Введите число:'))
    d=4*a
    print (d)
    
perimetr()
    
   