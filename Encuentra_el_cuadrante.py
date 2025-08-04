"""
Este programa te permite ingresar múltiples coordenadas hasta que el usuario
decida salir, agregue un manejo de errores para las entradas no válidas.

"""

def main():

    # Bucle 'while' se ejecuta hasta que el usuario decida salir.
    while True:
        print("\nIngrese las coordenadas para encontrar su cuadrante.")
        print("Escriba 'salir' en cualquier momento para terminar.")
        
        try:
            # Solicitud de la coordenada X.
            input_x = input("Ingrese la coordenada X: ")
            if input_x.lower() == 'salir':
                break
            coordenada_x = float(input_x)

            # Solicitud de la coordenada Y.

            input_y = input("Ingrese la coordenada Y: ")
            if input_y.lower() == 'salir':
                break
            coordenada_y = float(input_y)

            # Lógica para determinar el cuadrante (similar al primer ejemplo).

            if coordenada_x == 0 or coordenada_y == 0:
                print("El punto se encuentra sobre un eje. No pertenece a ningún cuadrante.")
            elif coordenada_x > 0 and coordenada_y > 0:
                print("El punto se encuentra en el cuadrante I.")
            elif coordenada_x < 0 and coordenada_y > 0:
                print("El punto se encuentra en el cuadrante II.")
            elif coordenada_x < 0 and coordenada_y < 0:
                print("El punto se encuentra en el cuadrante III.")
            else:
                print("El punto se encuentra en el cuadrante IV.")

        except ValueError:
            
            # Manejo de error si se ingresa un valor no numérico.

            print("Error: Entrada no válida. Por favor, ingrese un número.")
        
    print("\nPrograma terminado. ¡Hasta la próxima!")


if __name__ == "__main__":
    main()