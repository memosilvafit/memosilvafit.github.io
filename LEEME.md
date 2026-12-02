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
- `assets/`: estilos, código, fotos y marca. Las entrevistas e historias se cargan desde la landing.
- `construir.py`: arriba están los episodios destacados del podcast (`DESTACADOS`) y las redirecciones del WordPress viejo (`REDIRECCIONES`).

## Vista previa
Configuración `sitio` en `~/Claude/.claude/launch.json` (puerto 4322).
