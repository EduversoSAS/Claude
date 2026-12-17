---
name: ig-video
description: >-
  Produce the finished Reel video for @iedigital from an approved script: generate
  the talking-head with HeyGen, then edit it automatically (brand overlays, full
  subtitles, cards, zooms, closing with slogan and WhatsApp, sound effects) and
  deliver two MP4 files. Use when the user says "genera el video", "haz el video
  del reel", "edita el video", "no tengo tiempo de hacer los videos", or after
  /ig-reel when the script is approved.
---

# ig-video: del guion aprobado al MP4 final

Trabaja en español, con "usted". **Nada se publica solo**: esta skill entrega los archivos;
el usuario los publica (regla del repositorio). Lee primero `~/.claude/instagram/voice.md`
(identidad visual, plantilla observada y reglas del prompt de edición) y, si hace falta,
`.claude/instagram/brand/prompt-edicion-remotion.md` (prompt original del equipo).

## Qué entra y qué sale

- **Entra:** el guion aprobado de `/ig-reel` (texto hablado exacto) y su lista de tarjetas con tiempos.
- **Sale:** `<nombre>_editado.mp4` (sin efectos) y `<nombre>_editado_sfx.mp4` (con efectos), en `.claude/skills/ig-video/out/`.
- **Formato:** técnicos y validación, 1080×1920 (9:16). Colegio Virtual, 1080×1350 (4:5).

## Paso A. Generar el vocero con HeyGen (Composio)

1. Si HeyGen no está conectado: `COMPOSIO_SEARCH_TOOLS` y luego `COMPOSIO_MANAGE_CONNECTIONS` (toolkit `heygen`); entregue el enlace al usuario y espere su "listo".
2. Pida **una sola vez** el `avatar_id` y el `voice_id` del vocero de @iedigital (el mismo avatar y voz de los videos de descubrimiento; no cambiarlos para corregir retención). Guárdelos en `voice.md`, sección "Producción de video".
3. Revise cuota con `HEYGEN_V2_USER_REMAINING_QUOTA` y **avise el gasto de créditos antes de generar**.
4. `HEYGEN_V2_VIDEO_GENERATE`: solo texto hablado (sin rótulos ni indicaciones), `aspect_ratio` y `dimension` según el servicio, fondo del vocero ya definido por el equipo. Una escena. Máximo 5.000 caracteres.
5. Sondee `HEYGEN_RETRIEVE_VIDEO_STATUS_DETAILS` con pausas hasta `completed` y descargue el MP4 a una carpeta propia (no dentro de `remotion/`).
6. Si HeyGen no está disponible, el usuario puede entregar el MP4 del vocero: se sigue desde el Paso B.

## Paso B. Preparar guion y tarjetas

- `guion.txt`: el texto hablado exacto, una frase por línea.
- `tarjetas.txt`: una tarjeta por línea, separada por `|`:
  `inicio_s | duración_s | tipo | título | subtítulo | lado | color | acento | ítem1;ítem2`
  - tipos: `stat` (dato grande), `chip` (etiqueta), `list` (ítems que aparecen uno a uno);
  - lados: `left`, `right`, `bottom`; colores: `aguamarina`, `mostaza`, `azul`;
  - `acento = 1` solo para **el dato más importante** (coral y zoom de refuerzo).
- Reglas (del prompt del equipo y del manual M-GI-02): máximo 3 elementos a la vez; cada tarjeta se entiende en menos de 2 s; el texto refuerza y no repite el audio; **no se oculta al vocero**, las tarjetas van como gráfico lateral o superpuesto; ningún subtítulo cae sobre la cara; el blanco siempre presente.

## Paso C. Editar y renderizar

```bash
cd .claude/skills/ig-video/remotion && npm install      # solo la primera vez
bash ../tools/edit.sh <vocero.mp4> guion.txt tarjetas.txt "Nombre del servicio" <segundo_en_que_aparece_el_nombre> "(+57) 304 623 7996" <nombre> [words.json]
```

`edit.sh` hace, en orden: `make_spec.py` (mide el video, reparte los tiempos de cada palabra, crea `edit.json`), render con Remotion (zoom con origen en la línea de los ojos, subtítulos completos, logo, tarjeta inferior con el programa, cierre de 3 s con logo, eslogan en blanco y número de WhatsApp) y `sfx.py` (efectos sintetizados desde cero: pop, blip, whoosh solo en salidas, riser solo hacia el cierre, impact en el dato clave, chime de marca).

- **Tiempos por palabra:** primero `python3 ../tools/words.py vocero.mp4 guion.txt words.json` (Whisper, ya instalado con `pip install openai-whisper`; descarga el modelo la primera vez) y páselo como último argumento. Con `words.json` son exactos. Sin él, se reparten según la voz detectada: sirve, pero **debe revisarse** el sincronismo en una imagen fija antes de entregar.
- Antes de entregar, genere 3 imágenes fijas (`npx remotion still src/index.ts Edit salida.png --frame=N --browser-executable=/opt/pw-browsers/chromium`) y **míralas**: tarjetas fuera de la cara, textos legibles, subtítulos dentro del cuadro, cierre con eslogan y número.
- La zona segura (nada en y<230 ni y>1440 en 1080×1920) aplica a lo que no sea el cierre; si algo choca con la interfaz de Instagram, súbalo con `layout.subTop`/`cardTop` en `edit.json`.

## Modo B: video de stock con voz en off (sin vocero)

Para cuando no hay vocero (ver "Formato B" en `voice.md`). Reemplaza el Paso A.

1. **Voz en off:** audio del guion con la voz "Diego 5" (HeyGen sin avatar) o una muestra en otro servicio de voz. Un `.mp3` o `.wav`.
2. **Clips de stock:** busque y descargue un clip por idea (3 a 6 s). Fuentes: Freepik (con la clave API de la cuenta, pendiente de conectar), o Pexels/Pixabay. Escenas sin personas reconocibles y sin diplomas ni sellos oficiales. Anote fuente e ID de cada clip.
3. **`clips.txt`:** una línea por clip: `inicio_s|ruta/clip.mp4|recorte_inicial_s`. El inicio de cada clip coincide con el cambio de idea del guion.
4. **Render:** `STOCK_CLIPS=clips.txt [STOCK_SIZE=1080x1350] bash ../tools/edit.sh voz.mp3 guion.txt tarjetas.txt "Programa" <seg> "(+57) 304 623 7996" nombre [words.json]`. El editor pone los clips en silencio, la voz en off, subtítulos grandes al centro, tarjetas, velo oscuro, push-in lento y el cierre de marca. Sin zoom a los ojos.
5. **Revisión:** igual que en el modo vocero: imágenes fijas de al menos tres momentos y del cierre antes de entregar. Entregue los dos MP4 y la lista de clips con su fuente.

## Entrega

Rutas de los dos MP4, resumen de escenas (qué, dónde, cuándo), decisiones creativas y suposiciones. Sea honesto: no se puede oír el audio, los niveles de efectos son conservadores y se ofrece ajustarlos; los tiempos de subtítulos sin Whisper son aproximados.

## Límites (decirlos siempre)

- La skill no publica. Publicar con Composio exige que el usuario cambie la regla del `CLAUDE.md` y confirme cada vez.
- Las Stories con stickers (quiz, caja de preguntas, enlace) no se pueden publicar por la API: se arman en la app.
- El video sale de lo que genere HeyGen; la calidad del vocero depende del avatar.
