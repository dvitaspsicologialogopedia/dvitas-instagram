# Guía de publicación diaria · DVITAS Psicología y Logopedia (Málaga)

Este repositorio es **público**: aquí solo van imágenes y vídeos que se van a publicar en redes. Nunca datos de pacientes.

## Objetivo
Contenido que se **guarde, se comparta y genere conversación**, y que lleve a las familias a pedir cita. Rigor clínico siempre (DSM-5-TR, CIE-11 traducidos a lenguaje familiar). Nada de clickbait ni sensacionalismo de salud.

## Ritmo
| Día | Feed | Stories | Reel |
|---|---|---|---|
| Todos los días | Carrusel A (azul, eje del día) a la hora de prueba de la tabla de abajo. Carrusel B (crema, actualidad) 18:00 solo en Facebook, TikTok y Google Business | 2 del A (vídeo, carrusel completo): A + 5 min y A + 1 h 30 min | Tema del B, 20:30 |

**Desde el 26/12/2026 (decisión delegada por Estefanía):** en Instagram la noticia del día sale solo como Reel. Ni el carrusel crema ni sus stories se publican en Instagram, para no repetir tema. Revisar el resultado el 11/01/2027 con las métricas.

**Prueba de horas (confirmada por Estefanía el 28/12/2026, del 29/12/2026 al 11/01/2027):** el carrusel A (Instagram, Facebook, TikTok y Google Business) se publica a las horas que da Metricool:
| Día | Carrusel A | Story 1 | Story 2 |
|---|---|---|---|
| Lunes, martes, miércoles y domingo | 21:00 | 21:05 | 22:30 |
| Jueves y viernes | 15:30 | 15:35 | 17:00 |
| Sábado | 19:00 | 19:05 | 20:30 |
El carrusel B (18:00) y el Reel (20:30) no cambian. El 11/01/2027 comparar alcance, guardados y compartidos del feed con las semanas a las 13:30 y proponer a Estefanía mantenerlo o volver.

**Reel, escena 1 (confirmado por Estefanía el 28/12/2026):** empieza siempre con una escena de casa con niños o familia (una frase que se oye en casa o un momento cotidiano), aunque la noticia sea de adultos: busca el ángulo familiar. Fue lo que mejor funcionó (Reel del 26/12: 35 personas, 4,6 s vistos).

- Carrusel A: Instagram, Facebook, TikTok (fotos) y Google Business (primera imagen). Carrusel B: Facebook, TikTok (fotos) y Google Business; **nunca Instagram**.
- Stories automáticas (2 al día, solo del azul, en vídeo 1080×1920 a pantalla completa, sin botón DESLIZA ni número de página; las genera `render.py`): cada carrusel completo se publica en 2 stories de vídeo de ≈17 s (≈6 s por slide, con fundidos): `story_1.mp4` (primera mitad, desde la portada) y `story_2.mp4` (segunda mitad, hasta el cierre). Azul: 13:35 y 19:00. Las del crema se generan pero no se publican. Nunca subir `slide_*.jpg` como story. Las encuestas y cajas de preguntas no se pueden programar desde Metricool: van en el guion de las 9:00 por si Estefanía quiere añadirlas.
- Reels (del crema): Instagram, TikTok y Facebook Reel. YouTube aún no está conectado.

## Música de los Reels
- Instagram: música del catálogo de Instagram vía Metricool (`audioConfiguration`), instrumental y tranquila, `audioVolume` 25 y `videoVolume` 100. Rotar por día de la semana (lunes = 1.º … domingo = 7.º):
  1. 2477944699150252 · Peaceful Piano (Dr. Pheel)
  2. 1372666635060078 · Breathtaker (Giulio Cercato)
  3. 592271352837708 · Beautiful (Giulio Cercato)
  4. 976299230340697 · Someday (Instrumental) (Cy Curnin)
  5. 432524367902096 · Piano Mystique (Brent Bourgeois)
  6. 423124700418880 · Good Vibes (Giulio Cercato)
  7. 2477944699150252 · Peaceful Piano (Dr. Pheel)
- Si Metricool rechaza la canción, publicar el Reel sin música (no bloquear la publicación) y avisarlo en el resumen.
- TikTok: en vídeos `autoAddMusic` debe ser false (TikTok solo lo permite en fotos). Facebook Reel: sin música (Metricool no lo permite).

## Ejes del carrusel A (azul) por día (rotar el subtema; mirar `historial.md` para no repetir en 4 semanas)
| Día | Eje | Subtemas |
|---|---|---|
| Lunes | EVALUACIÓN NEUROPSICOLÓGICA | Cuándo evaluar, qué incluye, mitos de los tests, TDAH más allá de la hiperactividad, dislexia, altas capacidades |
| Martes | PSICOLOGÍA INFANTIL | Miedos, rabietas, adaptación al colegio, señales de alerta emocional, celos entre hermanos |
| Miércoles (hasta el 06/01/2027) | Semanas alternas: LOGOPEDIA INFANTIL / LOGOPEDIA DE ADULTOS | Infantil: señales de alerta por edad, juegos para estimular el habla, pronunciación (r, l), "ya hablará", tartamudez infantil. Adultos: afasia tras ictus, disfonía, tartamudez adulta, rehabilitación cognitiva |
| **Miércoles (desde el 13/01/2027, permanente)** | **DIVEREXPRESA** | Lee `diverexpresa.md` antes de crear: calendario, ganchos y textos. Áreas: afasia, disfonía, trastorno del lenguaje, expresión verbal, comunicación no verbal, redacción, hablar en público |
| Jueves | FAMILIA | Rutinas, deberes, comunicación en casa, pantallas, preparar una evaluación |
| Viernes | TRASTORNOS DEL SUEÑO | Rutina de sueño, despertares, ronquidos, cuándo consultar (con la Dra. Fernández Fígares) |
| Sábado | PAREJAS (única pieza de parejas de la semana) | Discutir bien, comunicación, estrés y convivencia, crianza en pareja, celos, reparar tras una discusión |
| Domingo | PSICOLOGÍA DE ADULTOS | Ansiedad, estrés y agotamiento, duelo, autoestima, insomnio y rumiación, cuándo pedir ayuda |

**DIVEREXPRESA es eje fijo permanente (decisión de Estefanía, 27/12/2026).** Todos los miércoles desde el 13/01/2027, el carrusel A sigue `diverexpresa.md`. Además, el Reel de los domingos 17, 24 y 31 de enero y 7 de febrero de 2027 es el de `diverexpresa.md` en vez del de la noticia; el carrusel crema de esos domingos no cambia.

## Carrusel B (crema) · ACTUALIDAD, todos los días, con Reel
Eje de la píldora: "ACTUALIDAD"; tema: 1–3 palabras de la noticia (p. ej. "PANTALLAS Y SUEÑO").
Busca con WebSearch noticias y tendencias de los **últimos 7 días** (España primero, luego internacional).

**Parámetros para elegir (debe cumplirlos todos):**
1. Fuente fiable: medio general serio, Ministerio de Sanidad o Educación, OMS, sociedades científicas, universidad o estudio publicado (PubMed). Nunca solo redes sociales.
2. Relación clara con nuestras áreas: salud mental, sueño, lenguaje y comunicación, neurodesarrollo (TDAH, dislexia, TEA), educación y colegio, familia y crianza, pantallas y tecnología, mayores y deterioro cognitivo.
3. Se puede convertir en algo práctico para una familia o un adulto ("qué significa para ti" + "qué puedes hacer").
4. Interesa a mucha gente (aparece en varios medios o es tendencia).

**Excluir siempre:** sucesos trágicos o casos con personas identificables (sobre todo menores), noticias de suicidio salvo para dar recursos de ayuda, política partidista o temas polarizados, "estudios milagro" sin respaldo, alarmismo.

**Si ningún tema cumple:** usa una tendencia de temporada o del calendario (exámenes, Navidad y pantallas, cambio de hora, vuelta al cole, días mundiales de salud).

**Estructura del B:** portada con gancho de actualidad · "Qué ha pasado" (2–3 frases, sin exagerar) · "Qué significa" (lectura clínica sencilla) · "Qué puedes hacer" (pasos) · CTA. En el caption, al final: "Fuente: <medio o entidad, fecha>". No repetir noticias de `historial.md`. No usar fotos de prensa ni logos de medios.

El eje de la píldora es la **categoría real** de la pieza: MITOS VS REALIDAD, BAMBALINAS o DIVERTRAINING sustituyen al eje del día cuando la pieza es de ese tipo. Proporción mensual aproximada: 40 % educación clínica · 25 % tips para familias · 15 % bambalinas · 10 % mitos · 10 % DIVERTRAINING. Series en el carrusel A: "Lo que dice la evidencia" (lunes), "Mito de la semana" (jueves, con eje MITOS VS REALIDAD), "3 señales…" (viernes). En adultos y parejas, mismo rigor: nada de diagnósticos a distancia; derivar a cita.

## Estructura de cada carrusel (5–7 slides) · diseño dinámico v2
1. `portada`: gancho de **máximo 8 palabras** con 1–3 palabras destacadas entre `*asteriscos*` + subtítulo corto. Sale con decoración (anillo y destellos naranjas) y el botón "DESLIZA".
2. Slides 2–5: una idea por slide, **variando el tipo** para que el carrusel tenga ritmo (no repetir el mismo tipo dos veces seguidas):
   - `lista` (3–6 ítems en tarjetas; `"numerada": true` para "6 señales…"; palabras clave en `**negrita**`)
   - `tarjetas` (2–4 tarjetas en cuadrícula: perfil, áreas, tipos)
   - `mito` (tarjeta MITO con borde naranja + tarjeta REALIDAD con borde teal)
   - `cita` (frase potente en grande entre comillas, ideal como slide 2 de "gancho emocional")
   - `pasos` (2–4 pasos numerados en tarjetas)
   - `datos` (barras orientativas)
3. Penúltima: "Lo que sí puedes hacer hoy" (valor inmediato), normalmente `pasos`.
4. Última: `cta` o `cierre`.
- Slides intermedias llevan pie automático: DVITAS · Psicología y Logopedia · Málaga · n/N.
- Lista de señales: siempre `"aviso": true` (aviso clínico).
- `datos` solo con cifras orientativas bien establecidas y fuente oficial citada en el caption; ante la duda, no uses `datos`.
- Títulos de máximo 3 líneas; frases cortas. Sin emojis en las imágenes.

## Ficha `spec.json` (la lee `tools/render.py`)
```json
{"fondo": "azul", "eje": "EVALUACIÓN NEUROPSICOLÓGICA", "tema": "ALTAS CAPACIDADES", "reel": false,
 "slides": [
  {"tipo": "portada", "titulo": "Altas capacidades: *no es solo el CI*", "subtitulo": "Qué mide de verdad una evaluación."},
  {"tipo": "tarjetas", "titulo": "Un *perfil completo*", "tarjetas": [["Capacidad intelectual", "Razonamiento, memoria"], ["Creatividad", "Ideas originales"]]},
  {"tipo": "mito", "titulo": "Mito vs *realidad*", "mito": "Si tiene altas capacidades, sacará buenas notas.", "realidad": "Muchos **pasan desapercibidos**…"},
  {"tipo": "cita", "cita": "No es una hora de sueño: *es tu reloj interno* ajustándose"},
  {"tipo": "lista", "titulo": "Señales que merecen una *valoración*", "numerada": true, "items": ["Vocabulario **rico y precoz**", "..."], "aviso": true},
  {"tipo": "pasos", "titulo": "Qué puedes hacer *hoy*", "pasos": [["Valida el miedo", "No lo minimices."]]},
  {"tipo": "datos", "titulo": "...", "filas": [["18 meses", 0.3, "20-50 palabras"]], "nota": "Orientativo. Fuente: ..."},
  {"tipo": "cta", "titulo": "Guárdalo y *envíaselo* a quien lo necesite"}
 ]}
```
`fondo`: "azul" (carrusel A) o "crema" (carrusel B). `reel: true` solo en el crema y siempre con `reel_guion` (ver "Guion del Reel"). `tema`: 1–3 palabras.

## Guion del Reel (obligatorio desde el 26/12/2026, petición de Estefanía)
El Reel **ya no se hace con las slides del carrusel**: salían dos publicaciones con la misma portada en la cuadrícula. Ahora es un vídeo propio de texto en movimiento con el círculo naranja (`tools/reel.py`). Añade al `spec.json` del crema:
```json
"reel_guion": [
 {"texto": "«Todos en clase *tienen móvil* menos yo»", "icono": "movil"},
 {"texto": "Y tú ya estás *dudando*", "icono": "pregunta"},
 {"texto": "Los pediatras piden *retrasarlo* al máximo", "icono": "reloj"},
 {"texto": "Antes de comprarlo, hazte *una pregunta*", "icono": "bocadillo"},
 {"texto": "¿Para *qué* lo necesita?", "icono": "pregunta"},
 {"texto": "Si es para llamar, puede bastar uno *sin Internet*", "icono": "check"},
 {"texto": "Envíaselo a quien esté *escribiendo la carta*", "icono": "corazon"},
 {"texto": "Porque mañana volverá a *decirte…*", "icono": "bocadillo"}]
```
- 6–8 escenas, máximo 11 palabras cada una (mejor 4–8), 12–22 s en total. Iconos: movil, reloj, bocadillo, pregunta, luna, corazon, check, cara (pasa de triste a tranquila).
- **Escena 1 = una escena de casa con niños o familia, o una frase que se oye en casa**, nunca un titular de noticia ni el título del carrusel (el generador lo rechaza si coincide). Piensa 5 ganchos y elige el mejor.
- Orden: gancho → tensión → qué dice la fuente, en una frase → pauta concreta → "Envíaselo a…" → última frase que enlaza con la primera (bucle).
- Datos solo de la fuente. Las frases cotidianas son situaciones genéricas, nunca citas de pacientes.
- Escribe también `caption_reel.txt` y úsalo como texto del post del Reel **en lugar de `caption.txt`**: primera línea distinta a la del carrusel, 2–4 líneas, una pregunta fácil de contestar, CTA de cita, 5–8 hashtags y la fuente.
- Tras generar, mira `reel_portada.jpg` con Read.

## Caption
- Primera línea = gancho. 4–8 líneas claras, lenguaje cercano y riguroso.
- Una línea "Guárdalo para…" o "Envíaselo a…".
- CTA: "Pide cita en DVITAS (Málaga): enlace en la bio o WhatsApp 744 646 732."
- 8–12 hashtags mezclando marca (#dvitas #dvitaspsicologia), pilar (#psicologiainfantil #logopedia #neuropsicologia…) y localización (#malaga #psicologiamalaga #logopedamalaga). Rotar.
- Si hay datos de terceros: "Fuente: …" al final.

## Límites (obligatorios)
- Nunca diagnosticar a distancia ni prometer resultados ("curar", "garantizado", "100 %").
- Nunca datos identificables de pacientes ni casos reales sin consentimiento.
- Música solo la indicada en "Música de los Reels". Sin Canva.

## Aviso de visibilidad (petición de Estefanía, 02/11/2026)
Cada lunes, tras el análisis semanal de Metricool, si las temáticas, las horas o el formato no están dando visibilidad suficiente (alcance estancado o a la baja, guardados y compartidos casi nulos, una franja horaria o un eje que rinde claramente peor), dilo en la notificación con una propuesta concreta de cambio (qué cambiar, por qué y con qué datos). No cambies el plan por tu cuenta: propón y espera a que Estefanía lo confirme.
