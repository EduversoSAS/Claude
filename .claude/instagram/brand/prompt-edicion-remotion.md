# Prompt de edición de video (Remotion), versión del equipo de @iedigital

Fuente: archivo PROMPTEdicion.docx entregado por la institución el 16/12/2026, copiado textualmente. Es el prompt con el que se editan los videos de descubrimiento y remarketing (talking-head + motion graphics + efectos de sonido) en el equipo del usuario, con Remotion, en Windows. Esta sesión no ejecuta ese flujo; el texto sirve para que los guiones y los textos en pantalla salgan compatibles con él.

---

1.  **EDICIÓN**

\## TAREA: Vamos a editar automáticamente el vídeo (talking-head) con motion graphics + efectos de sonido, usando Remotion, tanto para el video de aspecto 9:16, como para el video de aspecto 4:5

Quiero que edites un vídeo añadiendo textos, gráficos, animaciones, zooms y efectos de\
sonidos sincronizados con lo que se dice, y me entregues un MP4 final. Hazlo TODO de\
principio a fin, tomando tú las decisiones creativas. Tienes permiso para instalar lo\
que falte y para decidir el diseño. Sé honesto cuando algo sea una suposición.

\## ENTRADA

-   Vídeo: [\"C:\\remotion-work\\Sesions\\Diseño\\Diseño4a5.mp4\"]{.mark}

-   Idioma del audio: \[\[es\]\]

-   Entrega junto al original dos archivos: \<nombre\>\_editado.mp4 (sin SFX) y\
    \<nombre\>\_editado_sfx.mp4 (con efectos de sonido).

\## IDENTIDAD VISUAL

\- Tipografía: Raleway \-- ExtraBold/800 en la primera palabra o primera línea del título, Light/300 en el resto del título, Bold/700 subtítulos (usa \@remotion/google-fonts/Raleway). Títulos con interletraje e interlineado comprimidos.\
- Fondo de marca: #15152B → #2E2E6B (azul noche, degradado lineal horizontal; aproximado)\
- Color 1: #178192 (turquesa/aguamarina) - Color 2: #DD9F23 (ámbar)\
- Degradado: linear-gradient(135deg, #E3B02C 0%, #E6762A 50%, #E5261F 100%) (amarillo-naranja-rojo de las formas decorativas de las portadas; aproximado)\
- Acento (SOLO para el dato/palabra más importante, nunca decoración): #CA5C49 (coral) - Texto: #FFFFFF\
- Isotipo / marca de agua: Isotipo \"ied\" a todo color (burbuja de diálogo sobre libro abierto), sin el texto \"Instituto Educativo Digital\", pequeño en una esquina y respetando el área de protección. Sobre fondos claros, usar la versión positiva en azul marino o negro.\`\`\
- Criterios extra de marca (opcional): Tono educativo, tecnológico, confiable y cercano (conectividad y futuro). El blanco debe estar siempre presente. Formas con esquinas redondeadas: diagonales gruesas con degradado, líneas finas amarillas y cuadrículas de puntos. Fotografías en duotono. Máximo un color complementario por composición, y nunca más del 20% del área. Prohibido rotar, deformar, recolorear o descomponer el logo, y no combinar isotipo y logotipo. Eslogan: \"EL FUTURO LO DECIDES TÚ\" (en recuadro blanco) y \"NOSOTROS TE FORMAMOS\", en mayúsculas.\`\
ENTORNO (instala en silencio lo que falte)

-   Node.js LTS + proyecto Remotion (paquetes alineados) + \@remotion/google-fonts

-   FFmpeg y FFprobe

-   Python 3.11 + openai-whisper (numpy viene incluido)

-   En Windows/PowerShell, refresca el PATH antes de cada comando:\
    \$env:PATH = \[System.Environment\]::GetEnvironmentVariable(\"PATH\",\"Machine\") + \";\" + \[System.Environment\]::GetEnvironmentVariable(\"PATH\",\"User\")

PASO 1 \-- ANALIZA el vídeo (antes de diseñar nada)

1.  ffprobe → resolución, fps y duración. Calcula durationInFrames = ceil(dur\*fps).

2.  Detecta los CORTES reales:\
    ffmpeg -i in.mp4 -vf \"select=\'gt(scene,0.03)\',showinfo\" -an -f null - (baja a 0.012\
    si el fondo es estático). Apunta los timestamps de corte.

3.  Transcribe con Whisper (modelo \"small\", idioma correcto, word_timestamps=True) y\
    vuelca a JSON segmentos + palabras con tiempos. Es tu ÚNICA fuente para sincronizar.

4.  Extrae 2-3 frames crudos con ffmpeg y MÍRALOS para: (a) saber dónde está la cara/ojos\
    (no taparlos), y (b) detectar si el creador YA trae intro animada, transición de marca\
    o subtítulos quemados (¡no los pises!).

5.  Diseña la narrativa a partir del texto: hilo, énfasis y, si hay clímax (ranking,\
    conclusión, CTA), resérvalo para el final.

PASO 2 \-- Proyecto Remotion

-   Copia el vídeo a public/, úsalo de fondo con OffthreadVideo + staticFile.

-   theme.ts con tokens de color, degradado y helpers de easing reutilizables\
    (animIn=ease-out, animOut=ease-in, lifecycle=entra/permanece/sale, slide).

-   Una carpeta por vídeo (src/video\_\<id\>/), composición 1920x1080 (o la del vídeo) a 30fps,\
    registrada en src/Root.tsx.

\## CRITERIOS DE MOTION GRAPHICS (obligatorios)

-   Jerarquía clara: cada gráfico se entiende en \<2 s.

-   Easing PROFESIONAL: entradas ease-out, salidas ease-in. NUNCA lineal.

-   Los textos REFUERZAN, no repiten, lo que dice el audio (una etiqueta, un dato, un chip).

-   Acento SOLO en el dato clave de cada gráfico.

-   Profundidad: parallax sutil (capas a distinta velocidad).

-   Máximo 3 elementos simultáneos; cada escena sale antes de saturar.

-   Sincroniza cada aparición con los timestamps de las palabras/énfasis.

-   Consistencia: animaciones del mismo tipo, misma duración y curva.

\## COMPOSICIÓN Y VARIEDAD (muy importante)

-   NO abras siempre con una tarjeta arriba-izquierda: es un hábito. Elige la forma y\
    posición de cada gráfico SEGÚN EL CONTENIDO (banda inferior a todo ancho, lateral\
    izq/der, abajo-centro, pantalla completa\...). Varía entre escenas.

-   ALTERNA overlays (persona visible, gráficos a los lados sin tapar la cara) con AL MENOS\
    una escena a PANTALLA COMPLETA (la persona no se ve), e INNOVA/sé disruptivo en al menos\
    una escena por vídeo (p. ej.: staircase animado, balanza, ecuación de intercambio,\
    ecualizador, mini-terminal, chat UI, interstitial de \"un momento después\", explainer\...).

-   Reserva un CIERRE potente (full-screen) si el contenido lo pide (ranking, CTA, marca).

-   LEGIBILIDAD: cualquier texto suelto sobre el vídeo (sobre todo centrado-abajo y en\
    degradado) DEBE llevar respaldo: panel \[\[rgba(29,27,56,0.86)\]\] con blur(8px), borde\
    sutil y sombra, y/o text-shadow: 0 2px 8px rgba(0,0,0,0.6). Si no, se pierde con el fondo.

-   RESPETA lo que ya trae el creador: retrasa tus animaciones hasta DESPUÉS de su intro;\
    deja limpias sus transiciones; oculta tu marca de agua mientras haya un full-screen\
    (suyo o tuyo) en pantalla.

\## ZOOMS DE CÁMARA (clave para que se vea pro)

-   Aplica zoom al vídeo de fondo con transform-origin en la LÍNEA DE LOS OJOS (\~50% 29%)\
    para que los ojos NO suban al hacer zoom (si suben, marea). Escala SIEMPRE ≥ 1.0 (sin bordes).

-   Si HAY cortes: en cada corte haz un PUNCH de zoom rápido (\~12-15%, ease-out \~7 frames)\
    que disimula el salto, alternando zoom/base. Cero zoom lento monótono.

-   Si es TOMA CONTINUA (sin cortes): usa push-ins lentos y MOTIVADOS por los énfasis\
    (entrada ease-out y luego HOLD), no un in/out mecánico.

-   Los cambios de escala \"ocultos\" tras un full-screen o una transición se sienten naturales.

PASO 3 \-- VALIDA con stills ANTES de renderizar

-   Renderiza stills (npx remotion still) de los frames clave y MÍRALOS (léelos como imagen):\
    que ninguna tarjeta tape la cara, que no haya bordes negros por el zoom, que los textos\
    se lean, y que las escenas full-screen queden on-brand. Corrige y repite.

PASO 4 \-- Render del vídeo (sin sonido)

-   npx remotion render \<Comp\> \<nombre\>\_editado.mp4 (libx264 crf 18, audio original AAC).

PASO 5 \-- EFECTOS DE SONIDO (sintetizados desde cero, NO librerías de terceros)\
Crea un script Python con numpy que SINTETICE los SFX y los mezcle con FFmpeg sobre el\
audio original, cada uno clavado al timestamp de su animación. La VOZ es prioridad.

-   Bed estéreo de la duración del vídeo, coloca cada efecto, limita y mezcla:\
    \[0:a\]\[1:a\]amix=inputs=2:normalize=0 + alimiter=limit=0.97.

-   Biblioteca de timbres DISTINTOS: whoosh (ruido filtrado con paneo), pop/clic (blip corto),\
    pop-acento (campana 2 armónicos), blip \"di-dit\" (UI de aparición), swipe (zip corto para\
    wipes), chime (campana de marca), stamp (golpe seco), impact (thump grave con pitch-drop,\
    versión \"big\" para clímax), riser (BUILD de tensión), sparkle (arpegio agudo), charge\
    (medidor llenándose).

-   ASIGNACIÓN: apariciones → blip/pop; whoosh SOLO en salidas (movimiento real); riser SOLO\
    en transición a full-screen; pops en escalera (suben/bajan de tono según el caso); chime\
    para marca/clímax/ganador; impact en reveals fuertes. NO repitas el whoosh para todo.

LECCIONES DE SONIDO (aplícalas de entrada)

-   El RISER no debe ser un tono senoidal que sube (suena a silbato de juguete): hazlo como\
    un BARRIDO DE RUIDO FILTRADO que se abre en brillo (\"shhh\" creciente) + sub grave de peso.

-   Un \"medidor que se llena\" (charge) NO debe ser un barrido de ruido (se confunde con el\
    whoosh): hazlo como un TREN DE MICRO-PULSOS que se acelera y sube de tono + un \"ding\" de\
    confirmación al llenarse.

-   Mantén cada efecto con timbre propio; niveles conservadores (acompañar, no tapar la voz).

CONVENCIONES

-   Cue de \"Mira\": usa el emoji \[\[👀\]\] (NO 👇: no hay nada que mirar abajo, está en la misma pantalla).

-   Correcciones de marca: si Whisper transcribe mal un nombre propio (p. ej. escribe \"Cloud\"\
    cuando es \"Claude\"/\"Claude Code\"), corrígelo en pantalla. Marca como suposición cualquier\
    nombre de herramienta del que no estés seguro.

ENTREGA

-   Dame las rutas de \_editado.mp4 y \_editado_sfx.mp4.

-   Resume las escenas (qué, dónde, cuándo) y las decisiones creativas.

-   Sé honesto: NO puedes oír el audio → di que los niveles de SFX son conservadores y ofrece\
    ajustarlos. Señala cualquier suposición (nombres, lados a los que se apunta, etc.).

-   (Opcional) Lanza Remotion Studio y dame la URL para previsualizar. 1. Tenga en cuenta el guion con el que fue elaborado el video y que encuentra en la imagen adjunta. 1. No oculte al vocero los textos de apoyo debe ir como gráfico lateral o superpuesto, manteniendo al vocero visible.\
    2. Agregar subtítulos completos, el guion hablado debe quedar subtitulado para reproducción sin sonido.\
    3. Mantener el cierre durante 2--3 segundos.

> 4\. Asegurese que ningún subtítulo caigan en la cara del vocero.
