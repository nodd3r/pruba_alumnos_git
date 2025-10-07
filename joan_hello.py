# joan_hello.py
def saludo(nombre: str = "Joan") -> str:
    return f"Hola, {nombre}. ¡Git y GitHub funcionando!"

if __name__ == "__main__":
    print(saludo())