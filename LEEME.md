# Sitio de memosilva.fit

Reemplaza el WordPress. Todo empuja al Coaching 1-1: el botón principal lleva al video de la landing (coaching.memosilva.fit).

## Cómo se arma
```
python3 construir.py
```
Genera `docs/`, que es lo que publica GitHub Pages. Baja el feed del podcast cada vez, así que la lista de episodios se actualiza sola al reconstruir.

## Dónde está cada cosa
- `plantilla.html`: menú, pie y píxel de Meta de todas las páginas.
- `paginas/`: Inicio, Resultados, Quién soy, Podcast, Blog, Aviso de privacidad y 404.
- `blog/`: un post por archivo. Los nuevos van en Markdown (`.md`) con este encabezado:
  ```
  ---
  titulo: Cómo combinar correr y pesas
  fecha: 2026-12-10
  descripcion: Una frase para Google y para la tarjeta del blog.
  categoria: Entrenamiento
  imagen: /assets/blog/mi-post/portada.jpg
  ---
  ```
  Con `borrador: si` no se publica. Para verlo en la vista previa: `python3 construir.py --borradores` (luego vuelve a construir sin la opción antes de hacer commit).
- `podcast/`: páginas propias de episodios (para buscadores e IA). Por episodio van dos archivos:
  - `<número>.md` con encabezado (`titulo`, `titulo_seo`, `slug`, `descripcion`, `invitado`, `invitado_rol`, `anuncios_inicio`, `relacionados`, `borrador`) y el resumen. `[12:34]` se vuelve un botón que lleva el audio a ese minuto; `[episodio 81](#ep-81)` liga a la página de ese episodio o, si no tiene, a Spotify.
  - `<número>.transcripcion.md`: la plática por turnos (`[0:00] **Memo:** …`).
  - Con página publicada, la tarjeta del episodio en /podcast/ lleva a ella en lugar de Spotify.
  - Cómo se hizo el 117 (prueba del 3 dic 2026): bajar el mp3 del feed, transcribir con el Whisper de la skill editor-video (`.venv/bin/python helpers/transcribe.py <mp3> --edit-dir <dir> --language es --prompt "nombres"`, unos 5 min por episodio), y armar con `herramientas/podcast/` (`leer.py` para leerlo con minutos, `armar_117.py` para los turnos y correcciones de nombres, `minutos.py` para el minuto exacto de una frase).
  - El mp3 de la plataforma a veces trae anuncios al inicio y al final, y a veces no. Los minutos cuentan desde que empieza la plática; `anuncios_inicio` es lo que se midió al transcribir y el reproductor lo ajusta solo.
- `assets/`: estilos, código, fotos y marca. Las entrevistas e historias se cargan desde la landing.
- `construir.py`: arriba están los episodios destacados del podcast (`DESTACADOS`) y las redirecciones del WordPress viejo (`REDIRECCIONES`).

## Vista previa
Configuración `sitio` en `~/Claude/.claude/launch.json` (puerto 4322).
