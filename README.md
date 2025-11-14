# Procesador de Video - Reducción de Velocidad

Herramienta para reducir la velocidad de videos (slow motion) manteniendo proporciones y calidad original.

## Requisitos

1. **Python 3.7+**
2. **FFmpeg** - Debe estar instalado en el sistema

### Instalación de FFmpeg

#### Windows:
- Descargar desde: https://ffmpeg.org/download.html
- O usar chocolatey: `choco install ffmpeg`
- O usar winget: `winget install ffmpeg`

#### Linux:
```bash
sudo apt update
sudo apt install ffmpeg
```

#### macOS:
```bash
brew install ffmpeg
```

### Instalación de dependencias Python

```bash
pip install -r requirements.txt
```

## Estructura de Carpetas

El proyecto usa una estructura organizada:

- **`assets/`** - Coloca aquí tus videos sin procesar
- **`output/`** - Los videos procesados se guardan automáticamente aquí

## Uso

### Desde línea de comandos:

```bash
python procesar_video.py <video_input> <factor_velocidad> [video_output]
```

**Parámetros:**
- `video_input`: Nombre del video (busca en `assets/`) o ruta completa
- `factor_velocidad`: Factor de reducción (0.0 a 1.0)
  - `0.5` = video 2x más lento
  - `0.25` = video 4x más lento
  - `0.1` = video 10x más lento
- `video_output`: (Opcional) Nombre del archivo de salida. Si no se especifica, se genera automáticamente en `output/`.

**Ejemplos:**

```bash
# Coloca tu video en assets/video.mp4, luego:
# Reducir velocidad a la mitad (2x más lento)
python procesar_video.py video.mp4 0.5
# El resultado se guarda en output/video_slowmotion.mp4

# Reducir velocidad a un cuarto (4x más lento)
python procesar_video.py video.mp4 0.25 video_lento.mp4
# El resultado se guarda en output/video_lento.mp4

# También puedes usar rutas completas
python procesar_video.py assets/mi_video.mp4 0.5
```

### Como módulo Python:

```python
from procesar_video import reducir_velocidad_video

# Reducir velocidad a la mitad
reducir_velocidad_video("video.mp4", factor_velocidad=0.5)

# Especificar archivo de salida
reducir_velocidad_video(
    "video.mp4", 
    factor_velocidad=0.25, 
    video_output="video_lento.mp4"
)
```

## Características

- ✅ Mantiene proporciones originales del video
- ✅ Preserva calidad original (mismo codec y bitrate)
- ✅ Mantiene audio sincronizado
- ✅ Soporta múltiples formatos de video (MP4, AVI, MOV, etc.)
- ✅ Procesamiento eficiente con múltiples threads

## Notas

- El procesamiento puede tardar dependiendo del tamaño y duración del video
- El archivo de salida será más grande que el original (más frames = más datos)
- Para videos muy largos, el proceso puede consumir bastante memoria

