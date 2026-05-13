from docx2pdf import convert
import os

# Definición de colores ANSI
CIAN = "\033[96m"
VERDE = "\033[92m"
ROJO = "\033[91m"
AMARILLO = "\033[93m"
RESET = "\033[0m"

def transformar_a_pdf(nombre_archivo_docx):
    # Genera el nombre de salida cambiando la extensión
    nombre_archivo_pdf = nombre_archivo_docx.replace(".docx", ".pdf")
    
    print(f"{CIAN}Convirtiendo {nombre_archivo_docx}...{RESET}")
    
    try:
        # Ejecuta la conversión
        convert(nombre_archivo_docx, nombre_archivo_pdf)
        print(f"{VERDE}Éxito: Archivo guardado como {nombre_archivo_pdf}{RESET}")
    except Exception as e:
        print(f"{ROJO}Error durante la conversión en {nombre_archivo_docx}: {e}{RESET}")

if __name__ == "__main__":
    archivos = [
        r"C:\Users\diego.DIEGOPC\OneDrive\castellano.docx",
        r"C:\Users\diego.DIEGOPC\OneDrive\metodología.docx",
        r"C:\Users\diego.DIEGOPC\OneDrive\orientación.docx",
        r"C:\Users\diego.DIEGOPC\OneDrive\Proyecto de investigación.docx"
    ]
    
    for archivo in archivos:
        if os.path.exists(archivo):
            transformar_a_pdf(archivo)
        else:
            print(f"{AMARILLO}Advertencia: El archivo {archivo} no existe.{RESET}")
    
    print(f"\n{VERDE}Proceso de conversión completado.{RESET}")
    input("Presiona Enter para salir...")
