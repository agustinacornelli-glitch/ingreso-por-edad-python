
# paso 1: Solicitar al usuario que ingrese la edad del cliente

edad= int (input("por favor , ingresa tu edad: "))

# paso 2: Verificar si la edad ingresada cumple con el requisito para ingresar a la discoteca

permitido= True if edad>=18 else False # ternario 

# paso 3:Mostrar al usuario si su cliente puede ingresar o no a la discoteca

if permitido:
    print (" El cliente puede ingresar a la discoteca")
else:
    print ("Lo sentimos mucho , el cliente no puede ingresar a la discoteca siendo menor de edad")    