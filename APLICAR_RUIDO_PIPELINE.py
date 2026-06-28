import numpy as np
import os

# Ruta al archivo original
ruta_npz = "/mnt/c/Users/sofia/Downloads/pipeline_artifacts/pipeline_artifacts/dataset_splits.npz"

def pipeline_ruido_completo():
    if not os.path.exists(ruta_npz):
        print(" Error: No se encuentra el archivo original en la ruta especificada.")
        return

    print(" Cargando dataset original...")
    with np.load(ruta_npz, allow_pickle=True) as datos:
        nuevos_datos = {}
        sigma_gauss = 0.5  # Nivel de ruido electrónico
        
        for llave in datos.files:
            matriz = datos[llave]
            
            # Aplicamos ruido SOLO a las entradas (X), no a las etiquetas (y)
            if "X" in llave and np.issubdtype(matriz.dtype, np.number):
                print(f" Procesando {llave}: Agregando Poisson + Gauss...")
                
                # Trabajamos en float32 para proteger la memoria RAM
                temp = matriz.astype(np.float32)
                
                # 1. Ruido de Poisson (Naturaleza estadística de las partículas)
                # Clip a 0 para evitar errores si hay valores negativos mínimos
                temp_pos = np.maximum(temp, 0)
                datos_con_poisson = np.random.poisson(temp_pos).astype(np.float32)
                
                # 2. Ruido Gaussiano (Ruido electrónico de los sensores CONDOR)
                ruido_g = np.random.normal(0, sigma_gauss, temp.shape).astype(np.float32)
                
                # Resultado final unificado
                nuevos_datos[llave] = datos_con_poisson + ruido_g
            else:
                print(f"Copiando {llave} sin cambios (Etiquetas/Metadatos)")
                nuevos_datos[llave] = matriz

        print("\n Guardando dataset procesado... (No cierres la terminal)")
        np.savez("dataset_PROCESADO_FINAL.npz", **nuevos_datos)
        print("\n ¡PROCESO COMPLETADO EXITOSAMENTE!")
        print("Archivo generado: dataset_PROCESADO_FINAL.npz")

if __name__ == "__main__":
    pipeline_ruido_completo()