
# Importamos el archivo usuario.py y lo identificamos con el alias modelo
import usuarios.usuario as modelo
import notas.acciones 

# Creamos la clase Acciones
class Acciones:

    # Método encargado de registrar un usuario
    def registro(self):

        # Mostramos un mensaje indicando que inicia el registro
        print("\nSe te registrará en el sistema...")

        # Solicitamos los datos del usuario por consola
        nombre = input("Ingresa tu nombre: ")
        apellidos = input("Ingresa tus apellidos: ")
        email = input("Ingresa tu email: ")
        password = input("Digita tu clave: ")

        # Creamos un objeto de la clase Usuario
        # Enviamos los datos solicitados al constructor __init__()
        usuario = modelo.Usuario(nombre, apellidos, email, password)

        # Llamamos al método registrar() de la clase Usuario
        # Este método se encarga de guardar los datos en MySQL
        # Recibimos una lista con el resultado de la operación
        registro = usuario.registrar()

        # Consultamos la primera posición de la lista
        # Si es mayor o igual a 1 significa que se insertó una fila
        if registro[0] >= 1:

            # Mostramos un mensaje de confirmación
            # registro[1] contiene el objeto Usuario
            # Accedemos a sus atributos nombre y email
            print(f"\nPerfecto {registro[1].nombre}, te has registrado con el email {registro[1].email}")

        # Si no se cumple la condición, mostramos un mensaje de error
        else:
            print("\nNo registrado correctamente")

    # Método encargado de iniciar el proceso de login
    def login(self):

        # Mostramos un mensaje solicitando la identificación del usuario
        print("\nIdentifícate para verificarte en el sistema")
        try:
        # Solicitamos el correo electrónico
           email = input("Ingresa tu email: ")

            # Solicitamos la contraseña
           password = input("Digita tu clave: ")

           usuario = modelo.Usuario('', '', email, password)
           login = usuario.identificar()

           if email == login[3]:
                print(f"\nBienvenido {login[1]}, has ingresado correctamente al sistema {login[5]}")
                self.proximasAcciones(login)
        except Exception as e:
            #print(type(e))
            #print(type(e).__name__)
            print(f"Login incorrecto: {e}")

    def proximasAcciones(self, usuarios):
        print("""
        Acciones disponible:
        -crear nota(crear)
        -mostrar tus notas(mostrar)
        -eliminar nota(eliminar)
        -para salir(salir)
        """)

        accion = input("que quieres hacer ? : ")

        hazEl = notas.acciones.Acciones()

        if accion == "crear":
            #print("Vamos a crear la nota")
            hazEl.crear(usuarios)
            self.proximasAcciones(usuarios)
        elif accion == "mostrar":
            #print("vamos a mostrar tu nota")
            hazEl.mostrar(usuarios)
            self.proximasAcciones(usuarios)
        elif accion == "eliminar":
            #print("vamos a mostrar tu nota")
            hazEl.eliminar(usuarios)
            self.proximasAcciones(usuarios)  
        elif accion == "salir":
            print(f"ok {usuarios[1]}, hasta pronto!!!")               
            exit()
                        
                      

    
    


