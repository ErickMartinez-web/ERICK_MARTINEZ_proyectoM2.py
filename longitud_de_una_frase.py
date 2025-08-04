"""
# Longitud de palabras.

# Este programa pide al usuario que ingrese una palabra y se valide su longitud.
  La palabra debe tener entre 4 y 8 letras para ser considerada "correcta".
  
"""

def validate_word_length(word: str) -> None:

    """
    Valida la longitud de una palabra y muestra un mensaje en consecuencia.

    Args: 
        word (str): La palabra a validar.
    """
    word_length = len(word)

    # Estructura de control de flujo 'if/elif/else' para manejar los diferentes casos de longitud.

    if word_length < 4:
        print(f"Hacen falta letras. Solo tiene {word_length} letras.")
    elif 4 <= word_length <= 8:
        print("La palabra es correcta.")
    else:  # Esto cubre los casos donde la longitud es > 8
        print(f"Sobran letras. Tiene {word_length} letras.")

def main():
    """
    Función principal del programa.
    """
    # Bucle 'while' para seguir pidiendo la palabra hasta que se ingrese una longitud válida o el usuario decida salir.

    while True:
        try:
            user_input = input("Introduce una palabra (o 'salir' para terminar): ")

            if user_input.lower() == 'salir':
                break

            # Se valida que la entrada sea una palabra y no un número.

            if not user_input.isalpha():
                print("Error: Por favor, introduce solo letras.")
                continue

            validate_word_length(user_input)

        except KeyboardInterrupt:

            # Manejo de la interrupción por teclado (Ctrl+C)

            print("\nPrograma terminado por el usuario.")
            break

# Este bloque asegura que main() se ejecute solo cuando el script se ejecute directamente.

if __name__ == "__main__":
    main()