numero=int(input("ingrese un numero:"))
print(f"numero ingresado: {numero}")
repeticiones=0

while numero != 0:
    repeticiones+=1
    numero=int(input("ingrese otro numero: "))
    print(f"numero ingresado: {numero}")

print(f"usted ingreso {repeticiones} numeros")
print("salio del  bucle while")

