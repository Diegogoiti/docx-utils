from docx import Document

print("Iniciando el proceso de reemplazo en el documento Word...")

# Cargamos el documento
doc = Document(r"C:\IEGOPC\OneDrive\castellano.docx")

reemplazo = r""

for paragraph in doc.paragraphs:
    for run in paragraph.runs:
        if reemplazo in run.text:
            # Reemplazamos el texto dentro del run para preservar su formato
            run.text = run.text.replace(reemplazo, r"")
           

# Guardamos la nueva versión
doc.save(r"C:\Users\diego.DIEGOPC\OneDrive\castellano.docx")
print("Reemplazo completado y documento guardado.")
input("Presiona Enter para salir...")
