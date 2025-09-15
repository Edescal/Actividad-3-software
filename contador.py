import os

DIRPATH = []
EXTENSIONES = ['.py', '.html', '.css', '.cs', '.js', '.txt']
IGNORAR_DIRECTORIOS = ['.env', '.vscode']
COMENTARIOS = ['//', '#']
COMENTARIOS_MULTILINEA = [('/*', '*/'), ('"""', '"""'), ("'''", "'''")]

def contador_lineas_archivo(ruta_archivo: str):
    """
    Función que cuenta líneas de un único archivo.

    Devuelve una tupla que contiene:

    1. Número de líneas de código
    2. Número de líneas en blanco
    3. Número de líneas comentadas

    La función toma en cuenta si el comentario es
    multilínea o de una sola línea de longitud
    """
    lineas_contadas = lineas_comentadas = lineas_vacias = 0
    in_block = False
    multi_end = None
    with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
        for linea in archivo:
            linea_sin_espacios = linea.strip()
            if not linea_sin_espacios:
                lineas_vacias += 1
                continue

            if in_block:
                lineas_comentadas += 1
                if multi_end in linea_sin_espacios: 
                    in_block = False
                continue

            # Busca inicio de un comentario multilínea
            for start, end in COMENTARIOS_MULTILINEA:
                if linea_sin_espacios.startswith(start):
                    lineas_comentadas += 1
                    resto = linea_sin_espacios[len(start):]
                    if end not in resto:  # si no se cierra en la misma línea
                        in_block = True
                        multi_end = end
                    break
            else:
                # Comentario de una sola línea
                if any(linea_sin_espacios.startswith(p) for p in COMENTARIOS):
                    lineas_comentadas += 1
                # Línea de código normal
                else:
                    lineas_contadas += 1
    return lineas_contadas, lineas_comentadas, lineas_vacias

def contador_lineas_directorio(ruta_directorio: str):
    """
    Esta función toma una ruta de un directorio y
    cuenta las líneas de todos los archivos en el 
    directorio y subdirectorios.
    """
    if not os.path.isdir(ruta_directorio):
        print(f'[ERROR] - No se proporcionó un directorio válido')
        return
    
    total_codigo = total_comentarios = total_vacias = 0
    print('Archivos leídos:')
    for root, dirs, f in os.walk(ruta_directorio):
        dirs[:] = [d for d in dirs if d not in IGNORAR_DIRECTORIOS]

        for file in f:
            if (not any(file.endswith(x) for x in EXTENSIONES)): continue

            t_cod, t_com, t_vac = contador_lineas_archivo(fr'{root}\{file}')
            total_codigo += t_cod
            total_comentarios += t_com
            total_vacias += t_vac
            print(f'{file}\tCódigo: {t_cod}\tComentarios: {t_com}\tBlanco: {t_vac}')

    print("\nRESULTADOS FINALES")
    print(f"➡ Código: {total_codigo}")
    print(f"➡ Comentarios: {total_comentarios}")
    print(f"➡ Vacías: {total_vacias}")
    print(f"➡ Cuenta total: {total_codigo + total_comentarios + total_vacias}")
    return total_codigo, total_comentarios, total_vacias

if __name__ == '__main__':
    with open('entrada.txt', mode='r', encoding='utf-8') as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith('#'): continue

            clave, valor = line.split(sep='=', maxsplit=1)
            clave.strip()
            valor.strip()

            if clave == "DIRPATH":
                DIRPATH = valor
            elif clave == "EXTENSIONES":
                EXTENSIONES = [v.strip() for v in valor.split(",")]
            elif clave == "IGNORAR_DIRECTORIOS":
                IGNORAR_DIRECTORIOS = [v.strip() for v in valor.split(",")]
            elif clave == "COMENTARIOS":
                COMENTARIOS = [v.strip() for v in valor.split(",")]
            elif clave == "COMENTARIOS_MULTILINEA":
                pares = [v.strip() for v in valor.split(";")]
                COMENTARIOS_MULTILINEA = []
                for p in pares:
                    partes = [x.strip() for x in p.split(",")]
                    if len(partes) == 2:
                        COMENTARIOS_MULTILINEA.append((partes[0], partes[1]))

    if DIRPATH:
        contador_lineas_directorio(DIRPATH)
        
