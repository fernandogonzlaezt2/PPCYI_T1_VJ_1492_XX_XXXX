import xml.etree.ElementTree as ET

class Vuelo:

    def __init__(self, codigo, origen, destino, duracion, aerolinea):
        self.codigo = codigo
        self.origen = origen
        self.destino = destino
        self.duracion = int(duracion)
        self.aerolinea = aerolinea

    def mostrar(self):
        print("\n===== INFORMACIÓN DEL VUELO =====")
        print("Código:", self.codigo)
        print("Origen:", self.origen)
        print("Destino:", self.destino)
        print("Duración:", self.duracion, "horas")
        print("Aerolínea:", self.aerolinea)



class GestorVuelos:

    def __init__(self):
        self.lista_vuelos = []  # Lista principal


    def codigo_existe(self, codigo):
        for vuelo in self.lista_vuelos:
            if vuelo.codigo == codigo:
                return True
        return False


    def cargar_archivo(self, ruta):

        try:
            arbol = ET.parse(ruta)
            raiz = arbol.getroot()

            agregados = 0
            repetidos = 0

            for nodo in raiz.findall("vuelo"):

                codigo = nodo.find("codigo").text
                origen = nodo.find("origen").text
                destino = nodo.find("destino").text
                duracion = nodo.find("duracion").text
                aerolinea = nodo.find("aerolinea").text

                if self.codigo_existe(codigo):
                    print("El vuelo", codigo, "ya está registrado.")
                    repetidos += 1
                else:
                    nuevo = Vuelo(codigo, origen, destino, duracion, aerolinea)
                    self.lista_vuelos.append(nuevo)
                    agregados += 1

            print("\nArchivo cargado correctamente.")
            print("Vuelos agregados:", agregados)
            print("Vuelos repetidos:", repetidos)

        except FileNotFoundError:
            print("No se encontró el archivo.")
        except ET.ParseError:
            print("El archivo XML tiene errores.")
        except Exception as e:
            print("Ocurrió un error:", e)


    def detalle_vuelo(self, codigo):

        for vuelo in self.lista_vuelos:
            if vuelo.codigo == codigo:
                vuelo.mostrar()
                return

        print("No existe un vuelo con ese código.")


    def agrupar_por_aerolinea(self):

        if not self.lista_vuelos:
            print("No hay vuelos cargados.")
            return

        print("\n===== VUELOS AGRUPADOS =====")

        aerolineas_mostradas = []

        for vuelo in self.lista_vuelos:

            if vuelo.aerolinea not in aerolineas_mostradas:
                print("\nAerolínea:", vuelo.aerolinea)

                for v in self.lista_vuelos:
                    if v.aerolinea == vuelo.aerolinea:
                        print(" -", v.codigo)

                aerolineas_mostradas.append(vuelo.aerolinea)


    def ordenar_por_duracion(self):

        if not self.lista_vuelos:
            print("No hay vuelos cargados.")
            return

        vuelos_ordenados = sorted(
            self.lista_vuelos,
            key=lambda v: v.duracion,
            reverse=True
        )

        print("\n===== VUELOS ORDENADOS =====")

        for vuelo in vuelos_ordenados:
            print(vuelo.codigo, "-", vuelo.duracion, "horas")



def menu():
    print("\n========= MENÚ =========")
    print("1. Cargar archivo XML")
    print("2. Detalle de vuelo")
    print("3. Agrupar por aerolínea")
    print("4. Ordenar por duración")
    print("5. Salir")


def main():

    gestor = GestorVuelos()

    while True:

        menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            ruta = input("Ingrese la ruta del archivo: ")
            gestor.cargar_archivo(ruta)

        elif opcion == "2":
            codigo = input("Ingrese el código del vuelo: ")
            gestor.detalle_vuelo(codigo)

        elif opcion == "3":
            gestor.agrupar_por_aerolinea()

        elif opcion == "4":
            gestor.ordenar_por_duracion()

        elif opcion == "5":
            print("Programa finalizado.")
            break

        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()