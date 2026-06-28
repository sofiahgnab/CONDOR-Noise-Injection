import numpy as np

# Rutas
ruta_original = "/mnt/c/Users/sofia/Downloads/pipeline_artifacts/pipeline_artifacts/dataset_splits.npz"
ruta_ruido = "dataset_PROCESADO_FINAL.npz"

try:
    original = np.load(ruta_original, allow_pickle=True)
    con_ruido = np.load(ruta_ruido, allow_pickle=True)

    # Vemos la primera llave disponible
    primera_llave = original.files[0]
    
    print(f"--- Comprobando llave: {primera_llave} ---")
    
    # Comparamos el primer valor numérico que encontremos
    valor_orig = original[primera_llave].flatten()[0]
    valor_ruido = con_ruido[primera_llave].flatten()[0]

    print(f"Valor Original: {valor_orig}")
    print(f"Valor con Ruido: {valor_ruido}")
    print(f"Diferencia: {valor_ruido - valor_orig}")
    
    if valor_orig != valor_ruido:
        print("\n ¡Confirmado! Los datos son diferentes. El ruido está ahí.")
    else:
        print("\n Los datos son iguales. Algo falló en la inyección.")

except Exception as e:
    print(f" Error al comparar: {e}")
