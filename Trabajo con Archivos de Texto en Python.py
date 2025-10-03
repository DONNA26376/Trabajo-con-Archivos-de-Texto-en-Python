# Escritura de archivo de texto en Python

# 1. Creacion de un archivo nuevo llamado "my_notes.txt" en modo escritura ("w")
#    Si el archivo ya existe, se sobrescribirá.
file = open("my_notes.txt", "w")

# 2. Escribir al menos tres líneas de notas personales en el archivo.
file.write("Nota 1: Hoy estoy aprendiendo a manejar archivos en Python.\n")
file.write("Nota 2: La práctica es fundamental para mejorar mis habilidades.\n")
file.write("Nota 3: Los comentarios ayudan a entender mejor el código.\n")

# 3. Cerrar el archivo después de escribir.
file.close()

# Lectura del archivo de texto en Python

# 4. Abrir el archivo en modo lectura ("r").
file = open("my_notes.txt", "r")

# 5. Leer el contenido del archivo línea por línea usando readline().
print("Contenido del archivo my_notes.txt:\n")
line = file.readline()  # leer la primera línea
while line:             # mientras haya contenido
    print(line.strip()) # mostramos la línea (strip() elimina el salto de línea)
    line = file.readline()  # leer la siguiente línea

# 6. Cerrar el archivo después de la lectura.
file.close()