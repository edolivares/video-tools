"""
Script para reducir la velocidad de un video (slow motion)
Mantiene proporciones y calidad original
"""

import os
import sys
from moviepy.editor import VideoFileClip
from pathlib import Path

# Carpetas por defecto
CARPETA_ASSETS = "assets"
CARPETA_OUTPUT = "output"


def reducir_velocidad_video(
    video_input: str,
    factor_velocidad: float = 0.5,
    video_output: str = None,
    mantener_calidad: bool = True
):
    """
    Reduce la velocidad de un video por un factor dado.
    
    Args:
        video_input: Ruta al video de entrada (si es solo el nombre, busca en carpeta assets)
        factor_velocidad: Factor de reducción (0.5 = mitad de velocidad, 0.25 = cuarta parte)
        video_output: Ruta al video de salida (opcional, se genera automáticamente en carpeta output)
        mantener_calidad: Si True, mantiene la calidad original del video
    
    Returns:
        Ruta al video procesado
    """
    # Crear carpetas si no existen
    os.makedirs(CARPETA_ASSETS, exist_ok=True)
    os.makedirs(CARPETA_OUTPUT, exist_ok=True)
    
    # Si el input es solo un nombre de archivo, buscar en assets
    input_path = Path(video_input)
    if not input_path.is_absolute() and input_path.parent == Path('.'):
        # Es solo un nombre de archivo, buscar en assets
        video_input = os.path.join(CARPETA_ASSETS, video_input)
    
    # Validar archivo de entrada
    if not os.path.exists(video_input):
        raise FileNotFoundError(
            f"El archivo {video_input} no existe.\n"
            f"Coloca tus videos sin procesar en la carpeta '{CARPETA_ASSETS}/'"
        )
    
    # Generar nombre de salida si no se proporciona
    if video_output is None:
        input_path = Path(video_input)
        nombre_salida = f"{input_path.stem}_slowmotion{input_path.suffix}"
        video_output = os.path.join(CARPETA_OUTPUT, nombre_salida)
    else:
        # Si el output es solo un nombre, ponerlo en la carpeta output
        output_path = Path(video_output)
        if not output_path.is_absolute() and output_path.parent == Path('.'):
            video_output = os.path.join(CARPETA_OUTPUT, video_output)
    
    print(f"Procesando video: {video_input}")
    print(f"Factor de velocidad: {factor_velocidad}x (el video será {1/factor_velocidad} veces más lento)")
    
    # Cargar el video
    video = VideoFileClip(video_input)
    
    # Calcular nueva duración
    nueva_duracion = video.duration / factor_velocidad
    
    print(f"Duración original: {video.duration:.2f} segundos")
    print(f"Nueva duración: {nueva_duracion:.2f} segundos")
    print(f"FPS original: {video.fps}")
    
    # Reducir velocidad usando speedx (método correcto para slow motion)
    # speedx multiplica la velocidad, así que pasamos el factor directamente
    video_lento = video.speedx(factor_velocidad)
    
    # Configurar parámetros de calidad
    codec = 'libx264' if mantener_calidad else 'libx264'
    bitrate = None  # None mantiene la bitrate original
    
    # Escribir el video procesado
    print(f"Guardando video procesado en: {video_output}")
    video_lento.write_videofile(
        video_output,
        codec=codec,
        bitrate=bitrate,
        audio_codec='aac',
        preset='medium',  # 'medium' balancea calidad y velocidad
        threads=4,
        logger=None  # Reducir output verboso
    )
    
    # Cerrar clips para liberar memoria
    video_lento.close()
    video.close()
    
    print(f"¡Video procesado exitosamente!")
    print(f"Archivo guardado en: {video_output}")
    
    return video_output


def main():
    """Función principal para uso desde línea de comandos"""
    if len(sys.argv) < 3:
        print("Uso: python procesar_video.py <video_input> <factor_velocidad> [video_output]")
        print(f"\nEstructura de carpetas:")
        print(f"  {CARPETA_ASSETS}/  - Coloca aquí tus videos sin procesar")
        print(f"  {CARPETA_OUTPUT}/  - Los videos procesados se guardan aquí")
        print("\nEjemplos:")
        print(f"  python procesar_video.py video.mp4 0.5")
        print(f"     (busca 'video.mp4' en {CARPETA_ASSETS}/ y guarda en {CARPETA_OUTPUT}/)")
        print(f"  python procesar_video.py {CARPETA_ASSETS}/video.mp4 0.25")
        print(f"  python procesar_video.py video.mp4 0.25 video_lento.mp4")
        print("\nFactor de velocidad:")
        print("  0.5 = video 2x más lento")
        print("  0.25 = video 4x más lento")
        print("  0.1 = video 10x más lento")
        sys.exit(1)
    
    video_input = sys.argv[1]
    factor_velocidad = float(sys.argv[2])
    video_output = sys.argv[3] if len(sys.argv) > 3 else None
    
    if factor_velocidad <= 0 or factor_velocidad >= 1:
        print("Error: El factor de velocidad debe estar entre 0 y 1 (exclusivo)")
        print("Ejemplo: 0.5 para reducir a la mitad la velocidad")
        sys.exit(1)
    
    try:
        reducir_velocidad_video(video_input, factor_velocidad, video_output)
    except Exception as e:
        print(f"Error al procesar el video: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

