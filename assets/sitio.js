/* Sitio de Memo Silva: menú, píxel, entrevistas, historias y buscador del podcast */
(function(){
const LANDING = 'https://coaching.memosilva.fit/';
const MEDIOS = 'https://coaching.memosilva.fit/assets/';   // los videos y carruseles viven en la landing
const IG = 'https://ig.me/m/memosilva.fit';

const rastrear = (ev, datos) => { try { window.fbq && fbq('track', ev, datos || {}); } catch(e){} };
const propio = (ev, datos) => { try { window.fbq && fbq('trackCustom', ev, datos || {}); } catch(e){} };

/* ===== Barra superior: sólida al bajar ===== */
const barra = document.getElementById('top'), btnMenu = document.getElementById('btn-menu'), panel = document.getElementById('panel');
const revisarBarra = () => barra && barra.classList.toggle('solida', scrollY > 24 || panel.classList.contains('abierto'));
addEventListener('scroll', revisarBarra, { passive: true }); revisarBarra();

/* ===== Menú en celular ===== */
if (btnMenu) btnMenu.addEventListener('click', () => {
  const abierto = panel.classList.toggle('abierto');
  btnMenu.setAttribute('aria-expanded', abierto);
  document.body.style.overflow = abierto ? 'hidden' : '';
  revisarBarra();
});

/* ===== Aparecer al bajar ===== */
const revelar = document.querySelectorAll('.revelar');
if ('IntersectionObserver' in window) {
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('visible'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
  revelar.forEach(el => io.observe(el));
} else revelar.forEach(el => el.classList.add('visible'));

/* ===== Abrir un testimonio cuando la liga apunta a él ===== */
function abrirTestimonio(){
  const id = decodeURIComponent(location.hash.slice(1));
  const el = id && document.getElementById(id);
  const d = el && el.querySelector('details.completo');
  if (d) { d.open = true; el.classList.add('visible'); }
}
abrirTestimonio();
window.addEventListener('hashchange', abrirTestimonio);

/* ===== Clics que llevan al video de la landing ===== */
document.querySelectorAll('a[href^="' + LANDING + '"]').forEach(a => a.addEventListener('click', () => propio('IrAlVideo', { desde: location.pathname })));
document.querySelectorAll('a[href^="https://ig.me/"],a[href*="instagram.com/memosilva.fit"]').forEach(a => a.addEventListener('click', () => rastrear('Contact', { content_name: 'Instagram sitio' })));

/* ===== Entrevistas en video ===== */
const ENTREVISTAS = [
  { id:'charlie', nombre:'Carlos “Charlie” Contreras', etiqueta:'Hyrox',                     cita:'“Fueron 10 años en donde no toqué una caminadora.”' },
  { id:'horacio', nombre:'Horacio',                    etiqueta:'Hyrox Dobles',              cita:'“En las clases sentía que iba progresando, pero tal vez en otros aspectos.”' },
  { id:'gerardo', nombre:'Gerardo',                    etiqueta:'Primer maratón',            cita:'“Sub 4 horas. Hice 3:59 con 30 segundos.”' },
  { id:'mel',     nombre:'Melissa Aguilar',            etiqueta:'Rumbo a su primer maratón', cita:'“Nunca creí haber corrido tantas distancias como lo hago hoy.”' },
  { id:'alex',    nombre:'Alex González',              etiqueta:'Primer maratón',            cita:'“Yo fui asmático de niño, jamás me hubiera visto corriendo.”' },
  { id:'jazmin',  nombre:'Jazmín García',              etiqueta:'Medio maratón y Hyrox',     cita:'“Mi último coach: si no te ibas a vomitar, no habías entrenado bien.”' },
  { id:'alfredo', nombre:'Alfredo Moreno',             etiqueta:'De Hyrox a Ironman',        cita:'“Lo hice una semana y no tenía energía ni para vivir conmigo mismo.”' }
];
const HISTORIAS = [
  { id:'luis',      nombre:'Luis Morales',      dato:'Hyrox Pro Dobles: de 1:48 a 1:20 h', extra:'28 min menos en 8 meses, sin lesionarse', n:12 },
  { id:'alfonso',   nombre:'Alfonso Quevedo',   dato:'Hyrox: de 2:27 a 1:28 h',      extra:'Y de 104 a 94 kg',                         n:2 },
  { id:'abraham',   nombre:'Abraham Ibarra',    dato:'Medio maratón: 33 min menos',  extra:'De 2:42:00 a 2:09:53 en 5 meses',          n:6 },
  { id:'jose',      nombre:'José Canales',      dato:'Peso muerto de 330 a 500 lb',  extra:'Y el Ultra Coahuila sin dejar el futbol',  n:14, videos:[2,5,7] },
  { id:'christian', nombre:'Christian Quezada', dato:'Ironman 70.3 Monterrey',       extra:'Después Hyrox y el Ultra 30K de Coahuila', n:13 },
  { id:'polo',      nombre:'Polo Canales',      dato:'Más fuerza y mejor glucosa',   extra:'Aunque viaja seguido por trabajo',         n:11, videos:[2,4,7,10] }
];

const botonVideo = '<a class="btn" href="' + LANDING + '">Quiero algo así: ver el video</a>';

const caja = document.getElementById('entrevistas');
if (caja) {
  document.body.insertAdjacentHTML('beforeend',
    '<div class="reproductor" id="reproductor" role="dialog" aria-modal="true" aria-label="Entrevista">' +
    '<div class="encabezado"><span id="rep-nombre"></span><button class="cerrar" id="rep-cerrar" type="button" aria-label="Cerrar">×</button></div>' +
    '<video id="rep-video" controls playsinline preload="none"></video><div class="abajo">' + botonVideo + '</div></div>');
  const rep = document.getElementById('reproductor'), repVideo = document.getElementById('rep-video');
  const lista = caja.dataset.cuantas ? ENTREVISTAS.slice(0, +caja.dataset.cuantas) : ENTREVISTAS;
  lista.forEach(e => {
    const b = document.createElement('button');
    b.className = 'tarjeta video'; b.type = 'button';
    b.setAttribute('aria-label', 'Ver la entrevista de ' + e.nombre);
    b.innerHTML = '<img src="' + MEDIOS + 'entrevistas/' + e.id + '.jpg" alt="" loading="lazy" width="720" height="1280">' +
      '<span class="etiqueta">' + e.etiqueta + '</span>' +
      '<div class="pie"><div class="cita">' + e.cita + '</div>' +
      '<div class="quien"><span>' + e.nombre + '</span><i aria-hidden="true">▶</i></div></div><span class="anillo"></span>';
    b.addEventListener('click', () => {
      document.getElementById('rep-nombre').textContent = e.nombre;
      repVideo.poster = MEDIOS + 'entrevistas/' + e.id + '.jpg';
      repVideo.src = MEDIOS + 'entrevistas/' + e.id + '.mp4';
      rep.classList.add('abierto'); document.body.style.overflow = 'hidden';
      repVideo.play().catch(() => {});
      rastrear('ViewContent', { content_name: 'Entrevista ' + e.nombre });
    });
    caja.appendChild(b);
  });
  const cerrarRep = () => { repVideo.pause(); repVideo.removeAttribute('src'); repVideo.load(); rep.classList.remove('abierto'); document.body.style.overflow = ''; };
  document.getElementById('rep-cerrar').addEventListener('click', cerrarRep);
  rep.addEventListener('click', ev => { if (ev.target === rep) cerrarRep(); });
  document.addEventListener('keydown', ev => { if (ev.key === 'Escape' && rep.classList.contains('abierto')) cerrarRep(); });
}

/* ===== Historias (carruseles) con visor ===== */
const carril = document.getElementById('historias');
if (carril) {
  document.body.insertAdjacentHTML('beforeend',
    '<div class="visor" id="visor" role="dialog" aria-modal="true" aria-label="Historia de un atleta">' +
    '<div class="barras" id="barras"></div>' +
    '<div class="encabezado"><span id="visor-nombre"></span><button class="cerrar" id="cerrar" type="button" aria-label="Cerrar">×</button></div>' +
    '<div class="medio" id="medio"></div>' +
    '<button class="zona atras" id="atras" type="button" aria-label="Anterior"></button>' +
    '<button class="zona adelante" id="adelante" type="button" aria-label="Siguiente"></button>' +
    '<div class="abajo">' + botonVideo + '</div></div>');

  HISTORIAS.forEach((h, i) => {
    const b = document.createElement('button');
    b.className = 'tarjeta'; b.type = 'button';
    b.setAttribute('aria-label', 'Ver la historia de ' + h.nombre);
    b.innerHTML = '<img src="' + MEDIOS + 'historias/' + h.id + '/01.jpg" alt="" loading="lazy" width="720" height="900">' +
      '<div class="pie"><div class="dato">' + h.dato + '</div><div class="extra">' + h.extra + '</div>' +
      '<div class="quien"><span>' + h.nombre + '</span><i aria-hidden="true">▶</i></div></div><span class="anillo"></span>';
    b.addEventListener('click', () => abrir(i));
    carril.appendChild(b);
  });

  const visor = document.getElementById('visor'), medio = document.getElementById('medio'), barras = document.getElementById('barras');
  let actual = 0, lamina = 0, timer = null, inicio = 0, restante = 0, pausado = false;
  const DURA = 7000;
  const ruta = (h, k) => MEDIOS + 'historias/' + h.id + '/' + String(k).padStart(2,'0') + ((h.videos||[]).includes(k) ? '.mp4' : '.jpg');

  function abrir(i){ actual = i; lamina = 1; visor.classList.add('abierto'); document.body.style.overflow = 'hidden'; rastrear('ViewContent', { content_name: 'Historia ' + HISTORIAS[i].nombre }); mostrar(); }
  function cerrar(){ clearTimeout(timer); visor.classList.remove('abierto'); document.body.style.overflow = ''; medio.innerHTML = ''; }
  function mostrar(){
    clearTimeout(timer); pausado = false;
    const h = HISTORIAS[actual];
    document.getElementById('visor-nombre').textContent = h.nombre;
    barras.innerHTML = '';
    for (let k = 1; k <= h.n; k++) { const i = document.createElement('i'); const b = document.createElement('b'); if (k < lamina) b.style.width = '100%'; i.appendChild(b); barras.appendChild(i); }
    const src = ruta(h, lamina), esVideo = src.endsWith('.mp4');
    medio.innerHTML = esVideo ? '<video src="' + src + '" autoplay muted playsinline></video>' : '<img src="' + src + '" alt="Lámina ' + lamina + ' de ' + h.n + ' de la historia de ' + h.nombre + '">';
    const barra = barras.children[lamina-1].firstChild;
    if (esVideo) {
      const v = medio.querySelector('video');
      v.addEventListener('timeupdate', () => { if (v.duration) barra.style.width = (v.currentTime / v.duration * 100) + '%'; });
      v.addEventListener('ended', siguiente);
      v.play().catch(() => {});
    } else { restante = DURA; correr(barra); }
    if (lamina < h.n) { const s = ruta(h, lamina+1); if (!s.endsWith('.mp4')) { const im = new Image(); im.src = s; } }
  }
  function correr(barra){
    inicio = performance.now();
    const base = DURA - restante;
    barra.style.transition = 'none'; barra.style.width = (base / DURA * 100) + '%';
    requestAnimationFrame(() => { barra.style.transition = 'width ' + restante + 'ms linear'; barra.style.width = '100%'; });
    timer = setTimeout(siguiente, restante);
  }
  function pausar(){
    if (pausado) return; pausado = true;
    const v = medio.querySelector('video'); if (v) { v.pause(); return; }
    clearTimeout(timer); restante = Math.max(0, restante - (performance.now() - inicio));
    const barra = barras.children[lamina-1].firstChild; const w = getComputedStyle(barra).width; barra.style.transition = 'none'; barra.style.width = w;
  }
  function seguir(){
    if (!pausado) return; pausado = false;
    const v = medio.querySelector('video'); if (v) { v.play().catch(()=>{}); return; }
    correr(barras.children[lamina-1].firstChild);
  }
  function siguiente(){
    const h = HISTORIAS[actual];
    if (lamina < h.n) { lamina++; mostrar(); }
    else if (actual < HISTORIAS.length - 1) { actual++; lamina = 1; rastrear('ViewContent', { content_name: 'Historia ' + HISTORIAS[actual].nombre }); mostrar(); }
    else cerrar();
  }
  function anterior(){
    if (lamina > 1) { lamina--; mostrar(); }
    else if (actual > 0) { actual--; lamina = HISTORIAS[actual].n; mostrar(); }
    else mostrar();
  }
  let presion = null, largo = false;
  ['atras','adelante'].forEach(id => {
    const z = document.getElementById(id);
    z.addEventListener('pointerdown', () => { largo = false; presion = setTimeout(() => { largo = true; pausar(); }, 220); });
    z.addEventListener('pointerup', () => { clearTimeout(presion); if (largo) { seguir(); return; } id === 'atras' ? anterior() : siguiente(); });
    z.addEventListener('pointerleave', () => { clearTimeout(presion); if (largo) { seguir(); largo = false; } });
    z.addEventListener('contextmenu', e => e.preventDefault());
  });
  document.getElementById('cerrar').addEventListener('click', cerrar);
  document.addEventListener('keydown', e => {
    if (!visor.classList.contains('abierto')) return;
    if (e.key === 'Escape') cerrar();
    if (e.key === 'ArrowRight') siguiente();
    if (e.key === 'ArrowLeft') anterior();
  });
  let y0 = null;
  visor.addEventListener('touchstart', e => { y0 = e.touches[0].clientY; }, { passive:true });
  visor.addEventListener('touchend', e => { if (y0 !== null && e.changedTouches[0].clientY - y0 > 90) cerrar(); y0 = null; });
}

/* ===== Podcast: buscador y "ver todos" ===== */
const todos = document.getElementById('todos-episodios');
if (todos) {
  const items = [...todos.querySelectorAll('.episodio')];
  const MOSTRAR = 20; let expandido = false;
  const btn = document.getElementById('ver-mas'), q = document.getElementById('buscar');
  const pintar = () => {
    const t = (q.value || '').trim().toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
    let visibles = 0;
    items.forEach(el => {
      const coincide = !t || el.dataset.busca.includes(t);
      const mostrar = coincide && (t || expandido || visibles < MOSTRAR);
      el.classList.toggle('oculto', !mostrar);
      if (coincide) visibles++;
    });
    btn.hidden = !!t || expandido || items.length <= MOSTRAR;
  };
  btn.addEventListener('click', () => { expandido = true; pintar(); });
  q.addEventListener('input', pintar);
  pintar();
}
/* ===== Carriles con flechas y barra de avance ===== */
document.querySelectorAll('[data-carril]').forEach(ctrl => {
  const c = document.getElementById(ctrl.dataset.carril); if (!c) return;
  const b = ctrl.querySelector('.progreso b');
  const pintar = () => {
    const max = c.scrollWidth - c.clientWidth;
    const vista = c.clientWidth / c.scrollWidth;
    b.style.width = Math.max(12, vista * 100) + '%';
    b.style.transform = 'translateX(' + (max > 0 ? (c.scrollLeft / max) * (1 / Math.max(vista, .12) - 1) * 100 : 0) + '%)';
  };
  ctrl.querySelectorAll('button[data-dir]').forEach(btn => btn.addEventListener('click', () => {
    const paso = (c.firstElementChild ? c.firstElementChild.getBoundingClientRect().width + 14 : 300) * (innerWidth > 760 ? 2 : 1);
    c.scrollBy({ left: paso * +btn.dataset.dir, behavior: 'smooth' });
  }));
  c.addEventListener('scroll', pintar, { passive: true }); addEventListener('resize', pintar); pintar();
});
/* ===== Páginas de episodios: reproductor y minutos ===== */
(function(){
  const r = document.querySelector('.audio-ep'); if (!r) return;
  const a = r.querySelector('audio'), btn = r.querySelector('.play'), barraA = r.querySelector('.barra'), lleno = barraA.querySelector('span'), t = r.querySelector('.tiempo');
  const totalTxt = t.textContent.split('/ ')[1] || '';
  // Los minutos de la página son los del episodio original. El mp3 que entrega la plataforma a veces trae
  // anuncios (al inicio, a media plática y al final) y a veces no. data-anuncios son los tramos medidos al
  // transcribir ("ini-fin, ini-fin" en segundos del mp3) y data-mp3 lo que duraba ese mp3.
  const original = +r.dataset.dur || 0, mp3 = +r.dataset.mp3 || 0;
  const tramos = (r.dataset.anuncios || '').split(',').map(x => x.trim().split('-').map(Number)).filter(x => x.length === 2 && !isNaN(x[0]) && x[1] > x[0]);
  const modo = () => {
    if (!a.duration || !original) return 'igual';
    if (Math.abs(a.duration - original) < 20) return 'igual';                  // sin anuncios
    if (mp3 && tramos.length && Math.abs(a.duration - mp3) < 20) return 'tramos'; // los mismos anuncios que se midieron
    return 'escala';                                                            // otros anuncios: se estiman
  };
  // Con otros anuncios, los espacios están en los mismos minutos del episodio, pero duran otra cosa: se reparte lo
  // que sobra en proporción a lo que duraba cada espacio medido. Sin tramos medidos, se supone la mitad al inicio.
  const totalAnuncios = tramos.reduce((t, [i, f]) => t + f - i, 0);
  let previo = 0;
  const huecos = tramos.map(([i, f]) => { const h = [i - previo, f - i]; previo += f - i; return h; }); // [minuto original, duración]
  const extra = () => Math.max(0, a.duration - original);
  const factor = () => Math.min(1, extra() / totalAnuncios);
  const aArchivo = s => {
    const m = modo(); if (m === 'igual') return s;
    if (m === 'escala') { if (!totalAnuncios) return s + extra() / 2; const k = factor(); let x = s; for (const [o, d] of huecos) { if (o <= s) x += d * k; else break; } return x; }
    let x = s; for (const [i, f] of tramos) { if (i <= x) x += f - i; else break; } return x;
  };
  const aOriginal = x => {
    const m = modo(); if (m === 'igual') return x;
    if (m === 'escala') { if (!totalAnuncios) return x - extra() / 2; const k = factor(); let s = x, corrido = 0; for (const [o, d] of huecos) { const p = o + corrido; if (x <= p) break; s -= Math.min(x - p, d * k); corrido += d * k; } return s; }
    let s = x; for (const [i, f] of tramos) { if (i < x) s -= Math.min(x, f) - i; } return s;
  };
  const fmt = s => { s = Math.max(0, Math.floor(s || 0)); const h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = String(s % 60).padStart(2, '0'); return h ? h + ':' + String(m).padStart(2, '0') + ':' + x : m + ':' + x; };
  let avisado = false;
  const conDatos = fn => { if (a.readyState >= 1) fn(); else { a.addEventListener('loadedmetadata', fn, { once: true }); a.preload = 'metadata'; a.load(); } };
  btn.addEventListener('click', () => a.paused ? a.play() : a.pause());
  a.addEventListener('play', () => {
    btn.textContent = 'Pausa'; r.classList.add('sonando');
    if (!avisado) { avisado = true; rastrear('ViewContent', { content_name: 'Podcast ' + r.dataset.ep }); }
  });
  a.addEventListener('pause', () => { btn.textContent = 'Seguir'; });
  a.addEventListener('timeupdate', () => {
    const ahora = aOriginal(a.currentTime), dur = original || a.duration;
    if (dur) lleno.style.width = Math.min(100, Math.max(0, ahora / dur * 100)) + '%';
    t.textContent = fmt(ahora) + ' / ' + (original ? fmt(original) : totalTxt);
  });
  barraA.addEventListener('click', e => {
    const caja = barraA.getBoundingClientRect(), f = (e.clientX - caja.left) / caja.width;
    conDatos(() => { a.currentTime = aArchivo(f * (original || a.duration)); a.play(); });
  });
  document.addEventListener('click', e => {
    const m = e.target.closest('.minuto'); if (!m) return;
    conDatos(() => { a.currentTime = aArchivo(+m.dataset.t); a.play(); });
  });
})();

/* ===== Cifras que cuentan al aparecer =====
   Suben desde 0; las que tienen data-baja (un año, como 2017) bajan desde el año actual.
   El número final ya está en el HTML para Google y para quien no tenga JavaScript. */
(function(){
  const grupos = document.querySelectorAll('.cifras');
  if (!grupos.length || !('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const hoy = new Date().getFullYear();
  const piezas = b => { const m = b.textContent.trim().match(/^(\D*)(\d+)(.*)$/); return m && { pre: m[1], fin: +m[2], post: m[3] }; };
  const datos = new Map();
  grupos.forEach(g => g.querySelectorAll('.cifra b').forEach(b => {
    const p = piezas(b); if (!p) return;
    p.ini = b.hasAttribute('data-baja') ? Math.max(hoy, p.fin) : 0;
    if (p.ini === p.fin) return;
    datos.set(b, p);
    b.textContent = p.pre + p.ini + p.post;
  }));
  const contar = (b, p, retraso) => setTimeout(() => {
    const dur = b.hasAttribute('data-baja') ? 1500 : 1700, t0 = performance.now();
    const paso = t => {
      const x = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - x, 3);
      b.textContent = p.pre + Math.round(p.ini + (p.fin - p.ini) * e) + p.post;
      if (x < 1) requestAnimationFrame(paso);
    };
    requestAnimationFrame(paso);
  }, retraso);
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    io.unobserve(e.target);
    let i = 0;
    e.target.querySelectorAll('.cifra b').forEach(b => { const p = datos.get(b); if (p) contar(b, p, 120 * i++); });
  }), { threshold: .35 });
  grupos.forEach(g => io.observe(g));
})();

/* ===== Carriles que avanzan solos (data-auto="ms"), como los certificados =====
   Se detienen mientras la persona los toca o pasa el mouse, y fuera de la pantalla. */
document.querySelectorAll('.carril[data-auto]').forEach(c => {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const cada = +c.dataset.auto || 3500;
  let quieto = false, visible = false, espera;
  const pausar = () => { quieto = true; clearTimeout(espera); };
  const seguir = (ms) => { clearTimeout(espera); espera = setTimeout(() => { quieto = false; }, ms); };
  c.addEventListener('pointerenter', pausar);
  c.addEventListener('pointerleave', () => seguir(1500));
  c.addEventListener('touchstart', pausar, { passive: true });
  c.addEventListener('touchend', () => seguir(6000), { passive: true });
  c.addEventListener('focusin', pausar);
  c.addEventListener('focusout', () => seguir(1500));
  if ('IntersectionObserver' in window) new IntersectionObserver(es => es.forEach(e => { visible = e.isIntersecting; }), { threshold: .5 }).observe(c);
  else visible = true;
  setInterval(() => {
    if (quieto || !visible || document.hidden) return;
    const max = c.scrollWidth - c.clientWidth; if (max <= 0) return;
    const ancho = c.firstElementChild ? c.firstElementChild.getBoundingClientRect().width + 14 : 300;
    if (c.scrollLeft >= max - 4) c.scrollTo({ left: 0, behavior: 'smooth' });
    else c.scrollBy({ left: ancho, behavior: 'smooth' });
  }, cada);
});
})();
