import os
import shutil
import time
fotos_movidas = []

camera = "/storage/emulated/0/DCIM/Camera"
screenshots = "/storage/emulated/0/DCIM/Screenshots"
download = "/storage/emulated/0/Download"

def mover_fotos_para_camera(origem, destino):
    numero_fotos_movidas = 0
    if os.path.exists(origem):
        for foto in os.listdir(origem):
            if foto.lower().endswith((".jpg", ".jpeg", ".png", ".gif")):
                caminho_antigo = os.path.join(origem, foto)
                if not foto in fotos_movidas:
                    shutil.move(caminho_antigo, destino)
                    numero_fotos_movidas += 1
                    fotos_movidas.append(foto)
                else:
                    print("A foto ja foi movida antes")
    else:
        print("O caminho nao existe")
        
    print(f"Quantidade de fotos movidas do caminho {origem}: {numero_fotos_movidas}")
    print("FOTOS QUE FORAM MOVIDAS:")
    for foto in fotos_movidas:
        print(foto)
        time.sleep(1.5)
    fotos_movidas.clear()
        
mover_fotos_para_camera(screenshots, camera)
mover_fotos_para_camera(download, camera)