salario=float(input("Ingrese su salario: "))
anti=int(input("Ingrese sus años de antiguedad:"))
if salario<2500 or anti>10:
    total=(salario*0.20)+salario
    print("Su sueldo total es : ",total)
else:
    if (salario>=2500 or salario<=5000) and (anti>=5 or anti<=10):
        total=(salario*0.10)+salario
        print("Su sueldo total es : ",total)
    else:
        total=(salario*0.05)+salario
        print("Su sueldo total es : ",total)