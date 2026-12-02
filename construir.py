#!/usr/bin/env python3
"""Arma el sitio de memosilva.fit en la carpeta docs/ (lo que publica GitHub Pages).

Uso:  python3 construir.py            (baja el feed del podcast; si falla usa el guardado)
      python3 construir.py --sin-red  (no baja nada)

Fuentes:
  plantilla.html      encabezado, menú y pie de todas las páginas
  paginas/*.html      una página por archivo; arriba lleva un bloque <!-- clave: valor -->
  blog/*.md|*.html    un post por archivo; arriba lleva un bloque --- clave: valor ---
  assets/             estilos, código, fotos y marca (se copian tal cual)
  datos/podcast.xml   copia del feed del podcast
"""
import html, json, os, re, shutil, sys, time, urllib.request
from datetime import date, datetime
from email.utils import parsedate_to_datetime, format_datetime
import xml.etree.ElementTree as ET

RAIZ = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.join(RAIZ, 'docs')
DOMINIO = 'https://memosilva.fit'
# False mientras memosilva.fit siga apuntando al WordPress: el sitio se revisa en memosilvafit.github.io sin que Google lo indexe.
# Cambiar a True el día que se mueva el DNS (agrega el archivo CNAME y quita el noindex).
EN_DOMINIO = True
FEED_PODCAST = 'https://anchor.fm/s/1077f7864/podcast/rss'
SPOTIFY = 'https://open.spotify.com/show/00pWQM6EIHqTI5yVYDNjdq'
APPLE = 'https://podcasts.apple.com/mx/podcast/m%C3%A1s-all%C3%A1-del-fitness/id1765238703'
YOUTUBE = 'https://www.youtube.com/@gsilvarojas'
LANDING = 'https://coaching.memosilva.fit/'
OG_DEFECTO = DOMINIO + '/assets/fotos/memo-hibrido-chaleco.jpg'
VERSION = time.strftime('%Y%m%d%H%M')
# Episodios que recomendamos para empezar (número del episodio)
DESTACADOS = [108, 117, 105, 106, 101, 114]
# Direcciones del WordPress viejo → a dónde mandarlas
REDIRECCIONES = {
    '/coaching-1-1/': LANDING,
    '/testimonios/': '/resultados/',
    '/testimonios-coaching-1-1/': '/resultados/',
    '/me/': '/sobre-mi/',
    '/islandia/': '/blog/islandia/',
    '/alimentacion-sustentable/': '/blog/alimentacion-sustentable/',
    '/politica-privacidad/': '/privacidad/',
    '/contacto/': '/', '/faq/': '/', '/reto-paleo/': '/', '/tienda/': '/', '/carrito/': '/',
    '/mi-cuenta/': '/', '/finalizar-compra/': '/', '/checkout/': '/', '/gallery-2/': '/',
    '/producto/reto-paleo/': '/', '/producto/reto-paleo-entrenamiento/': '/',
    '/producto/arms-abs-at-home-8-semanas-de-entrenamiento/': '/',
    # Posts del blog viejo (WordPress y WordPress.com)
    '/business-free-like-a-dream/': '/blog/creatina/',
    '/talk-about-your-accomplishment/': '/blog/endulzantes-artificiales/',
    '/what-does-it-take-to-be-successful/': '/blog/5-suplementos-que-no-sirven/',
    '/2020/09/18/creatina-todo-lo-que-tienes-que-saber/': '/blog/creatina/',
    '/2020/09/18/endulzantes-artificiales-maravillosos-o-mortales/': '/blog/endulzantes-artificiales/',
    '/2021/02/07/5-suplementos-que-no-sirven-de-nada/': '/blog/5-suplementos-que-no-sirven/',
    '/blog-fitness/': '/blog/', '/blog-2/': '/blog/', '/about/': '/sobre-mi/', '/contact/': '/',
    '/programas-de-entrenamiento-y-nutricion/': 'https://coaching.memosilva.fit/',
}
MESES = ['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre']

def esc(t): return html.escape(str(t), quote=True)
def fecha_larga(d): return '%d de %s de %d' % (d.day, MESES[d.month-1], d.year)
def fecha_corta(d): return '%d %s %d' % (d.day, MESES[d.month-1][:3], d.year)
def sin_acentos(t):
    import unicodedata
    return ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if unicodedata.category(c) != 'Mn')

def encabezado(texto, estilo):
    """Separa el bloque de datos de arriba del cuerpo."""
    if estilo == 'html':
        m = re.match(r'\s*<!--(.*?)-->\s*', texto, re.S)
    else:
        m = re.match(r'\s*---\n(.*?)\n---\n', texto, re.S)
    datos = {}
    if not m: return datos, texto
    for linea in m.group(1).strip().splitlines():
        if ':' in linea:
            k, v = linea.split(':', 1); datos[k.strip()] = v.strip()
    return datos, texto[m.end():]

# ---------- Markdown sencillo (para posts nuevos) ----------
def en_linea(t):
    t = esc(t).replace('&quot;', '"').replace('&#x27;', "'")
    t = re.sub(r'!\[([^\]]*)\]\(([^)\s]+)\)', r'<img src="\2" alt="\1" loading="lazy">', t)
    t = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lambda m: '<a href="%s"%s>%s</a>' % (m.group(2), '' if m.group(2).startswith(('/', DOMINIO)) else ' target="_blank" rel="noopener"', m.group(1)), t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', t)
    return t

def markdown(texto):
    out, lista, parrafo = [], None, []
    def cerrar_parrafo():
        if parrafo: out.append('<p>' + en_linea(' '.join(parrafo)) + '</p>'); parrafo.clear()
    def cerrar_lista():
        nonlocal lista
        if lista: out.append('<%s>%s</%s>' % (lista[0], ''.join('<li>%s</li>' % en_linea(x) for x in lista[1]), lista[0])); lista = None
    for linea in texto.splitlines():
        s = linea.strip()
        if not s: cerrar_parrafo(); cerrar_lista(); continue
        m = re.match(r'(#{2,4})\s+(.*)', s)
        if m: cerrar_parrafo(); cerrar_lista(); n = len(m.group(1)); out.append('<h%d>%s</h%d>' % (n, en_linea(m.group(2)), n)); continue
        m = re.match(r'([-*]|\d+\.)\s+(.*)', s)
        if m:
            cerrar_parrafo(); tipo = 'ol' if m.group(1)[0].isdigit() else 'ul'
            if not lista or lista[0] != tipo: cerrar_lista(); lista = (tipo, [])
            lista[1].append(m.group(2)); continue
        if s.startswith('>'): cerrar_parrafo(); cerrar_lista(); out.append('<blockquote><p>%s</p></blockquote>' % en_linea(s.lstrip('> '))); continue
        if re.match(r'!\[[^\]]*\]\([^)]+\)$', s): cerrar_parrafo(); cerrar_lista(); out.append('<figure>%s</figure>' % en_linea(s)); continue
        cerrar_lista(); parrafo.append(s)
    cerrar_parrafo(); cerrar_lista()
    return '\n'.join(out)

# ---------- Podcast ----------
def episodios():
    ruta = os.path.join(RAIZ, 'datos', 'podcast.xml')
    if '--sin-red' not in sys.argv:
        try:
            req = urllib.request.Request(FEED_PODCAST, headers={'User-Agent': 'Mozilla/5.0 (sitio memosilva.fit)'})
            datos = urllib.request.urlopen(req, timeout=30).read()
            ET.fromstring(datos)  # que sea XML válido antes de guardarlo
            open(ruta, 'wb').write(datos)
        except Exception as e:
            print('  aviso: no se pudo bajar el feed del podcast (%s); uso la copia guardada' % e)
    ns = {'itunes': 'http://www.itunes.com/dtds/podcast-1.0.dtd'}
    canal = ET.parse(ruta).getroot().find('channel')
    lista, vistos = [], {}
    for it in canal.findall('item'):
        titulo = (it.findtext('title') or '').strip()
        m = re.match(r'(\d+)\.\s*(.*)', titulo)
        num = int(m.group(1)) if m else None
        limpio = m.group(2).strip() if m else re.sub(r'^EXTRA:\s*', '', titulo)
        dur = (it.findtext('itunes:duration', namespaces=ns) or '').strip()
        if re.match(r'^\d+:\d+:\d+$', dur):
            h, mi, _ = map(int, dur.split(':')); dur = ('%d h %02d min' % (h, mi)) if h else ('%d min' % mi)
        elif dur.isdigit():
            s = int(dur); dur = ('%d h %02d min' % (s // 3600, s % 3600 // 60)) if s >= 3600 else '%d min' % (s // 60)
        ep = {'num': num, 'titulo': limpio, 'completo': titulo, 'liga': it.findtext('link') or SPOTIFY,
              'fecha': parsedate_to_datetime(it.findtext('pubDate')).date(), 'dur': dur, 'extra': titulo.startswith('EXTRA')}
        # Hay episodios en dos idiomas con el mismo número: nos quedamos con el de español
        if num is not None and num in vistos:
            otro = vistos[num]
            puntos = lambda t: len(re.findall(r'[áéíóúñ¿¡]', t)) + (5 if re.search(r'Doblaje|Presentando', t) else 0)
            if puntos(titulo) > puntos(otro['completo']): lista[lista.index(otro)] = ep; vistos[num] = ep
            continue
        if num is not None: vistos[num] = ep
        lista.append(ep)
    descripcion = re.sub(r'<[^>]+>', '', canal.findtext('description') or '').strip()
    imagen = canal.find('itunes:image', ns)
    return lista, descripcion, (imagen.get('href') if imagen is not None else '')

def tarjeta_episodio(e, oculto=False):
    n = ('%d' % e['num']) if e['num'] else 'EXTRA'
    busca = sin_acentos(e['completo'])
    return ('<a class="episodio" href="%s" target="_blank" rel="noopener" data-busca="%s"><span class="n">%s</span>'
            '<span class="t">%s</span><span class="m">%s · %s</span></a>') % (
        esc(e['liga']), esc(busca), n if len(n) < 5 else '+', esc(e['titulo']), fecha_corta(e['fecha']), esc(e['dur']))

# ---------- Blog ----------
def posts():
    lista = []
    carpeta = os.path.join(RAIZ, 'blog')
    for nombre in sorted(os.listdir(carpeta)):
        if not nombre.endswith(('.md', '.html')) or nombre.startswith('_'): continue
        texto = open(os.path.join(carpeta, nombre), encoding='utf-8').read()
        datos, cuerpo = encabezado(texto, 'md')
        if datos.get('borrador', '').lower() in ('si', 'sí', 'true') and '--borradores' not in sys.argv: continue
        slug = nombre.rsplit('.', 1)[0]
        cuerpo = markdown(cuerpo) if nombre.endswith('.md') else cuerpo
        palabras = len(re.sub(r'<[^>]+>', ' ', cuerpo).split())
        lista.append({'slug': slug, 'titulo': datos.get('titulo', slug), 'descripcion': datos.get('descripcion', ''),
                      'fecha': date.fromisoformat(datos.get('fecha', date.today().isoformat())),
                      'categoria': datos.get('categoria', 'Blog'), 'imagen': datos.get('imagen', ''),
                      'cuerpo': cuerpo, 'minutos': max(1, round(palabras / 220))})
    return sorted(lista, key=lambda p: p['fecha'], reverse=True)

def tarjeta_post(p):
    img = ('<div class="img"><img src="%s" alt="" loading="lazy"></div>' % esc(p['imagen'])) if p['imagen'] else ''
    return ('<a class="post" href="/blog/%s/">%s<div class="cuerpo"><span class="meta">%s · %s</span><h3>%s</h3><p>%s</p></div></a>') % (
        p['slug'], img, esc(p['categoria']), fecha_corta(p['fecha']), esc(p['titulo']), esc(p['descripcion']))

# ---------- Página completa ----------
PLANTILLA = open(os.path.join(RAIZ, 'plantilla.html'), encoding='utf-8').read()
SECCIONES = ['inicio', 'resultados', 'sobre-mi', 'podcast', 'blog']

def pagina(contenido, titulo, descripcion, ruta, activo='', imagen='', tipo='website', jsonld=None, og_titulo=None):
    url = DOMINIO + ruta
    imagen = imagen if imagen.startswith('http') else (DOMINIO + imagen if imagen else OG_DEFECTO)
    out = PLANTILLA
    for s in SECCIONES:
        out = out.replace('{{ACTIVO_%s}}' % s, ' aria-current="page"' if s == activo else '')
    reemplazos = {'TITULO': esc(titulo), 'DESCRIPCION': esc(descripcion), 'URL': url, 'OG_TIPO': tipo,
                  'OG_TITULO': esc(og_titulo or titulo), 'OG_IMAGEN': esc(imagen), 'VERSION': VERSION,
                  'ANIO': str(date.today().year),
                  'JSONLD': ('<script type="application/ld+json">%s</script>' % json.dumps(jsonld, ensure_ascii=False)) if jsonld else ''}
    for k, v in reemplazos.items(): out = out.replace('{{%s}}' % k, v)
    if not EN_DOMINIO: out = out.replace('</head>', '<meta name="robots" content="noindex">\n</head>', 1)
    return out.replace('{{CONTENIDO}}', contenido)

def escribir(ruta, texto):
    destino = os.path.join(SALIDA, ruta.strip('/'), 'index.html') if not ruta.endswith('.html') else os.path.join(SALIDA, ruta.strip('/'))
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    open(destino, 'w', encoding='utf-8').write(texto)

PERSONA = {'@type': 'Person', '@id': DOMINIO + '/#memo', 'name': 'Memo Silva', 'alternateName': 'Guillermo Silva',
           'jobTitle': 'Coach de atletas híbridos', 'url': DOMINIO + '/sobre-mi/', 'image': OG_DEFECTO,
           'sameAs': ['https://www.instagram.com/memosilva.fit/', YOUTUBE, 'https://www.tiktok.com/@gsilvarojas', SPOTIFY]}

def main():
    if os.path.exists(SALIDA): shutil.rmtree(SALIDA)
    shutil.copytree(os.path.join(RAIZ, 'assets'), os.path.join(SALIDA, 'assets'))

    eps, desc_pod, img_pod = episodios()
    lista_posts = posts()
    ultimo = next((e['num'] for e in eps if e['num']), len(eps))
    por_num = {e['num']: e for e in eps if e['num']}

    # Bloques que las páginas pueden usar
    hoy = date.today()
    recientes_blog = lista_posts  # los más nuevos primero
    bloque_blog = ''
    if recientes_blog:
        bloque_blog = ('<section class="sep"><div class="wrap"><div class="cabeza"><div><span class="eyebrow">Blog</span>'
                       '<h2>Lo último <span class="degradado">del blog</span></h2></div></div><div class="posts">%s</div>'
                       '<div class="centro"><a class="mas-link" href="/blog/">Ver todo el blog</a></div></div></section>') % ''.join(tarjeta_post(p) for p in recientes_blog[:3])
    bloques = {
        'EPISODIOS_RECIENTES': '<div class="episodios tres">%s</div>' % ''.join(tarjeta_episodio(e) for e in eps[:3]),
        'EPISODIOS_DESTACADOS': '<div class="episodios">%s</div>' % ''.join(tarjeta_episodio(por_num[n]) for n in DESTACADOS if n in por_num),
        'EPISODIOS_TODOS': '<div class="episodios" id="todos-episodios">%s</div>' % ''.join(tarjeta_episodio(e) for e in eps),
        'N_EPISODIOS': str(ultimo), 'TOTAL_EPISODIOS': str(len(eps)),
        'DESCRIPCION_PODCAST': esc(desc_pod.replace('Host: @memosilva.fit', '').strip()),
        'BLOQUE_BLOG': bloque_blog,
        'POSTS_TODOS': '<div class="posts">%s</div>' % ''.join(tarjeta_post(p) for p in lista_posts),
        'SPOTIFY': SPOTIFY, 'APPLE': APPLE, 'YOUTUBE': YOUTUBE, 'LANDING': LANDING,
    }
    # Portada del podcast, guardada en el sitio
    portada_pod = os.path.join(SALIDA, 'assets', 'podcast.jpg')
    if not os.path.exists(os.path.join(RAIZ, 'assets', 'podcast.jpg')) and img_pod and '--sin-red' not in sys.argv:
        try:
            req = urllib.request.Request(img_pod, headers={'User-Agent': 'Mozilla/5.0'})
            open(os.path.join(RAIZ, 'assets', 'podcast.jpg'), 'wb').write(urllib.request.urlopen(req, timeout=30).read())
            shutil.copy(os.path.join(RAIZ, 'assets', 'podcast.jpg'), portada_pod)
        except Exception as e: print('  aviso: sin portada del podcast (%s)' % e)

    mapa = []
    # Páginas
    for nombre in sorted(os.listdir(os.path.join(RAIZ, 'paginas'))):
        if not nombre.endswith('.html'): continue
        datos, cuerpo = encabezado(open(os.path.join(RAIZ, 'paginas', nombre), encoding='utf-8').read(), 'html')
        for k, v in bloques.items(): cuerpo = cuerpo.replace('{{%s}}' % k, v)
        ruta = datos.get('ruta', '/' + nombre[:-5] + '/')
        jsonld = None
        if datos.get('jsonld') == 'persona': jsonld = dict(PERSONA, **{'@context': 'https://schema.org'})
        if datos.get('jsonld') == 'podcast':
            jsonld = {'@context': 'https://schema.org', '@type': 'PodcastSeries', 'name': 'Más Allá del Fitness',
                      'description': desc_pod, 'url': DOMINIO + ruta, 'webFeed': FEED_PODCAST, 'image': img_pod, 'author': PERSONA}
        if datos.get('jsonld') == 'sitio':
            jsonld = {'@context': 'https://schema.org', '@graph': [PERSONA, {'@type': 'WebSite', 'name': 'Memo Silva', 'url': DOMINIO + '/', 'inLanguage': 'es-MX', 'publisher': {'@id': DOMINIO + '/#memo'}}]}
        escribir(ruta, pagina(cuerpo, datos.get('titulo', ''), datos.get('descripcion', ''), ruta,
                              activo=datos.get('menu', ''), imagen=datos.get('imagen', ''), jsonld=jsonld, og_titulo=datos.get('og_titulo')))
        if ruta.endswith('/'): mapa.append((ruta, datos.get('prioridad', '0.7')))

    # Posts
    for p in lista_posts:
        ruta = '/blog/%s/' % p['slug']
        otros = [o for o in lista_posts if o['slug'] != p['slug']][:2]
        portada = ('<div class="portada-post"><img src="%s" alt="" width="1400"></div>' % esc(p['imagen'])) if p['imagen'] and p['imagen'] not in p['cuerpo'][:400] else ''
        cuerpo = ('<article class="articulo"><div class="wrap angosto">'
                  '<span class="meta">%s · %s · %d min de lectura</span><h1>%s</h1><p class="lead">%s</p>%s'
                  '<div class="contenido" style="margin-top:32px">%s</div>'
                  '<aside class="llamado"><span class="eyebrow">Coaching 1-1</span><h2>¿Quieres un plan <span class="degradado">hecho para ti?</span></h2>'
                  '<p>Entreno en línea a corredores y atletas de Hyrox: carrera, fuerza y nutrición en un solo plan, revisado cada semana. En este video te explico cómo trabajo.</p>'
                  '<div><a class="btn" href="%s">Ver el video</a></div></aside>'
                  '</div></article>') % (esc(p['categoria']), fecha_larga(p['fecha']), p['minutos'], esc(p['titulo']), esc(p['descripcion']),
                                          portada, p['cuerpo'], LANDING)
        if otros:
            cuerpo += ('<section class="sep"><div class="wrap"><div class="cabeza"><div><span class="eyebrow">Sigue leyendo</span>'
                       '<h2>Más del blog</h2></div></div><div class="posts dos-col">%s</div></div></section>') % ''.join(tarjeta_post(o) for o in otros)
        jsonld = {'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': p['titulo'], 'description': p['descripcion'],
                  'datePublished': p['fecha'].isoformat(), 'author': PERSONA, 'mainEntityOfPage': DOMINIO + ruta,
                  'image': (DOMINIO + p['imagen']) if p['imagen'] else OG_DEFECTO, 'inLanguage': 'es-MX'}
        escribir(ruta, pagina(cuerpo, p['titulo'] + ' · Memo Silva', p['descripcion'], ruta, activo='blog',
                              imagen=p['imagen'], tipo='article', jsonld=jsonld, og_titulo=p['titulo']))
        mapa.append((ruta, '0.6'))

    # Redirecciones de las direcciones viejas
    for vieja, nueva in REDIRECCIONES.items():
        destino = nueva if nueva.startswith('http') else DOMINIO + nueva
        escribir(vieja, ('<!doctype html><html lang="es-MX"><head><meta charset="utf-8"><title>Esta página se movió</title>'
                         '<link rel="canonical" href="%s"><meta name="robots" content="noindex">'
                         '<meta http-equiv="refresh" content="0; url=%s"><script>location.replace(%s)</script></head>'
                         '<body><p>Esta página se movió a <a href="%s">%s</a>.</p></body></html>') % (destino, nueva, json.dumps(nueva), nueva, destino))

    # Feed del blog, mapa del sitio, robots, dominio
    items = ''.join('<item><title>%s</title><link>%s/blog/%s/</link><guid>%s/blog/%s/</guid><pubDate>%s</pubDate><description>%s</description></item>' % (
        esc(p['titulo']), DOMINIO, p['slug'], DOMINIO, p['slug'],
        format_datetime(datetime(p['fecha'].year, p['fecha'].month, p['fecha'].day, 12)), esc(p['descripcion'])) for p in lista_posts)
    os.makedirs(os.path.join(SALIDA, 'blog'), exist_ok=True)
    open(os.path.join(SALIDA, 'blog', 'feed.xml'), 'w', encoding='utf-8').write(
        '<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Blog de Memo Silva</title><link>%s/blog/</link>'
        '<description>Entrenamiento híbrido, carrera, fuerza y nutrición.</description><language>es-mx</language>%s</channel></rss>' % (DOMINIO, items))
    hoy_iso = date.today().isoformat()
    open(os.path.join(SALIDA, 'sitemap.xml'), 'w').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        ''.join('<url><loc>%s%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>\n' % (DOMINIO, r, hoy_iso, pr) for r, pr in mapa if r != '/404/') +
        '</urlset>\n')
    if EN_DOMINIO:
        open(os.path.join(SALIDA, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % DOMINIO)
        open(os.path.join(SALIDA, 'CNAME'), 'w').write('memosilva.fit\n')
    else:
        open(os.path.join(SALIDA, 'robots.txt'), 'w').write('User-agent: *\nDisallow: /\n')
    open(os.path.join(SALIDA, '.nojekyll'), 'w').write('')
    # 404 en la raíz (GitHub Pages la busca ahí)
    if os.path.exists(os.path.join(SALIDA, '404', 'index.html')):
        shutil.move(os.path.join(SALIDA, '404', 'index.html'), os.path.join(SALIDA, '404.html')); os.rmdir(os.path.join(SALIDA, '404'))

    print('Listo: %d páginas, %d posts, %d episodios (último #%s), %d redirecciones → docs/' % (
        len([m for m in mapa if not m[0].startswith('/blog/') or m[0] == '/blog/']), len(lista_posts), len(eps), ultimo, len(REDIRECCIONES)))

if __name__ == '__main__':
    main()
