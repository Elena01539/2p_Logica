edad=int(input("Ingrese su edad:"))
if edad>=18:
    print("Acceso concedido al sistema")
else:
    if edad<0:
        print("Edad no valida")
    else:
        print("Acceso denegado eres menor de edad")