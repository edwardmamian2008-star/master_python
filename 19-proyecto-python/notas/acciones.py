import notas.nota as modelo

class Acciones:
    def crear(self, usuarios):
        print(f"\nok {usuarios[1]} vamos a crear una nota ... ")

        titulo = input("Introduce el titulo de la nota: ")
        descripcion = input("Digite el contenido de la nota :")


        nota = modelo.Nota(usuarios[0], titulo, descripcion)
        guardar = nota.guardar()

        if guardar[0] >= 1:
            print(f"\n Perfecto has guardado la nota : {nota.titulo}")
        else :
            print("\n No se ha guardado la nota, lo siento {usuarios[1]}") 

    def mostrar(self, usuarios):
        print(f"\nvale {usuarios[1]} !!! aqui tienes tus notas : ")

        nota = modelo.Nota(usuarios[0] )
        notas = nota.listar() 

        for nota in notas:
            print("\n************************")
            print(nota[2])
            print(nota[3])
            print("\n************************")
    def eliminar (self, usuarios):
        print(f"\n ok {usuarios[1]}!! vamos a borrar la nota")

        titulo = input("introduce el titulo de la nota que vas a borrar : ")

        nota = modelo.Nota(usuarios[0], titulo)
        eliminar = nota.eliminar()

        if eliminar[0] >= 1:
            print(f"hemos borrado la nota :{nota.titulo}")
        else:
            print("no se ha podido borra la nota")    