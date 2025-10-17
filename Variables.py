num1 = 2
num2 = 5
suma = num1 + num2
print(str(suma+3)+"Piolin")
num1 = "Piolin"
print(num1)

tupla1 = (1, "Piolin", True)
L = [2, "Koko", False]
print(tupla1)
print(L)
#tupla1.__add__(3) las tuplas son inmutables
L.append(3)
L.insert(2, "Koko2")
print(L)
print(L)
#num1.count() Los tipos primitivos son objetos también