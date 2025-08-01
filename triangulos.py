print("INGRESE EL LADO A DEL TRIANGULO:")
a = float(input())
print("INGRESE EL LADO B DEL TRIANGULO:")
b = float(input())
print("INGRESE EL LADO C DEL TRIANGULO:")
c = float(input())

if a + b > c and a + c > b and b + c > a:
    if a == b == c:
        print("EL TRIANGULO ES EQUILATERO")
    elif a == b or a == c or b == c:
        print("EL TRIANGULO ES ISOSCELES")
    else:
        print("EL TRIANGULO ES ESCALENO")
else:
    print("LOS VALORES INGRESADOS NO FORMAN UN TRIANGULO")
