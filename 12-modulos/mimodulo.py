def holaMundo(nombre):
    return f"Hola {nombre} desde mi modulo"
# de 1
def validar_email(email):
    if "@" in email:
        return True
    else:
        return False

email = input("Ingresa tu direccion de email: ")

# para llamar la funcion y obtener el resultado
resultado = validar_email(email)

# se muestra el resultado de la validacion
if resultado == True:
    print("La direccion de correo es valida")

else:
    print("La direccion de correo no es valida., por favor ingresa una direccion valida")
# fin de 1