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
  - `<número>.md` con encabezado (`titulo`, `titulo_seo`, `slug`, `descripcion`, `invitado`, `invitado_rol`, `anuncios_mp3`, `duracion_mp3`, `youtube`, `youtube_texto`, `relacionados`, `borrador`) y el resumen. `[12:34]` se vuelve un botón que lleva el audio a ese minuto; `[episodio 81](#ep-81)` liga a la página de ese episodio o, si no tiene, a Spotify. `youtube` es la liga directa al video del episodio (si no hay, el botón lleva al canal).
  - `<número>.transcripcion.md`: la plática por turnos (`[0:00] **Memo:** …`). Se genera, no se edita a mano.
  - Con página publicada, la tarjeta del episodio en /podcast/ lleva a ella en lugar de Spotify.
- **Cómo se hace un episodio** (herramientas en `herramientas/podcast/`):
  1. Bajar el mp3 del feed y transcribir con el Whisper de la skill editor-video: `.venv/bin/python helpers/transcribe.py <mp3> --edit-dir <dir> --language es --prompt "nombres"` (unos 5 min por hora de audio en esta Mac).
  2. `leer.py <dir>/transcripts/N.json` para leer la plática con minutos.
  3. Escribir `turnos/N.json`: dónde empieza y termina, quién habla en cada turno, los anuncios de la plataforma y correcciones de nombres. `armar.py N <dir>` arma la transcripción; `armar.py N <dir> --minutos "frase"` da el minuto exacto de una frase. Instrucciones arriba de `armar.py`.
  4. Escribir `podcast/N.md` con `borrador: si`, revisar con `python3 construir.py --borradores` y publicar cuando Memo lo apruebe.
  - El mp3 de la plataforma a veces trae anuncios (DiDi, Clara, Luna) al inicio, a media plática y al final, y a veces no. Los minutos son los del episodio original; `anuncios_mp3` y `duracion_mp3` (los imprime `armar.py`) le dicen al reproductor cómo saltar al minuto correcto en cualquier caso.
- **Episodios nuevos, cada jueves:** `.github/workflows/episodios-podcast.yml` revisa el feed los jueves a las 9:00 (Ciudad de México). Si hay episodios nuevos, arma el sitio y lo publica solo. Como hace commits en main, antes de subir cambios desde aquí: `git pull --rebase`.
- `assets/`: estilos, código, fotos y marca. Las entrevistas e historias se cargan desde la landing.
- `construir.py`: arriba están los episodios destacados del podcast (`DESTACADOS`) y las redirecciones del WordPress viejo (`REDIRECCIONES`).

## Vista previa
Configuración `sitio` en `~/Claude/.claude/launch.json` (puerto 4322).
