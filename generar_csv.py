import os
import csv

# Configura las carpetas donde están las imágenes
folder_con_marca = "G:/Manu/manutorresph/Provincial u17 - 2025/Cipolletti vs Dina Huapi/Marca de agua"
folder_sin_marca = "G:/Manu/manutorresph/Provincial u17 - 2025/Cipolletti vs Dina Huapi/Ready"
output_csv = "woocommerce_productos.csv"
url_base = "https://manutorresph.com/wp-content/uploads/2025/05/"  # Base URL para las imágenes
precio_por_defecto = 4000  # Precio en tu moneda
precio_rebajado = 3000

# Configura la categoría deseada
categoria_personalizada = "Cipolletti vs Dina Huapi - Provincial U17"

# Crear un diccionario con las imágenes sin marca de agua para facilitar la búsqueda
imagenes_sin_marca = {}
for filename in os.listdir(folder_sin_marca):
    if filename.lower().endswith(('.jpg', '.jpeg', '.png', '.gif')):
        nombre_base = filename.replace("-R", "").replace("ñ", "n")
        nombre_sin_extension, extension = os.path.splitext(filename)  # Separar nombre y extensión
        extension = extension.lower()  # Asegurar que la extensión esté en minúsculas
        filename_correcto = nombre_sin_extension + extension
        imagenes_sin_marca[nombre_base] = url_base + filename_correcto
        print(f"URL agregada: {url_base + filename_correcto} con clave: {nombre_base}")

# Abrir archivo CSV para escritura
with open(output_csv, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    # Escribir encabezados mínimos
    writer.writerow(["Nombre", "Tipo", "Publicado", "Imágenes", "Precio normal", "Precio rebajado", "Categorías", "Nombre de la descarga", "URL de la descarga"])
    
    # Recorrer la carpeta con marca de agua
    for root, dirs, files in os.walk(folder_con_marca):
        for filename in files:
            if filename.lower().endswith(('.jpg', '.jpeg', '.png', '.gif')):
                nombre_sin_extension, extension = os.path.splitext(filename)
                extension = extension.lower()  # Asegurar que la extensión esté en minúsculas
                full_url_marca = url_base + nombre_sin_extension + extension

                product_name = filename.replace("ñ", "n")  # Mantener el nombre original

                # Buscar la URL correspondiente en la carpeta sin marca de agua
                download_url = imagenes_sin_marca.get(product_name, "")
                if download_url:
                    print(f"Se encontró la URL para {filename}: {download_url}")
                else:
                    print(f"No se encontró la URL para {filename}")

                # Crear el nombre de la descarga
                download_name = f"Descarga {product_name}"

                # Escribir la fila en el CSV
                writer.writerow([
                    product_name,
                    "simple, downloadable",
                    "1",
                    full_url_marca,
                    precio_por_defecto,
                    precio_rebajado,
                    categoria_personalizada,
                    download_name,
                    download_url
                ])

print(f"Archivo CSV generado: {output_csv}")