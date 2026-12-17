---
name: ig-daily
description: >-
  Daily Instagram routine for @iedigital, run step by step with the ig-* skills.
  Use when the user says "daily", "rutina de hoy", "qué publico hoy", "empecemos
  el día", or starts a session to work on Instagram. One step at a time, waits
  for the user's yes before moving on. Never posts anything.
---

# ig-daily: la rutina diaria de Instagram

Trabaja SIEMPRE en español, con la voz de `.claude/instagram/voice.md`.
**Nada se publica solo: estas skills escriben, el usuario publica.** Avanza un
paso por vez y espera el visto bueno ("sí", "siguiente") antes del siguiente.
Si el usuario dice "saltar", pasa al siguiente sin insistir.

## Paso 0. Preparar (siempre primero, en silencio)

1. `mkdir -p ~/.claude/instagram && cp .claude/instagram/voice.md ~/.claude/instagram/voice.md`
2. Si `~/.claude/skills/ig-reel` no existe: `cp -r .claude/skills/ig-* ~/.claude/skills/` (excepto que ya se cargaron como skills del proyecto).
3. Lee `voice.md`. Si tiene campos "por confirmar" que el paso de hoy necesita
   (ritmo, cámara, CTA), pregunta SOLO eso, una vez, y actualiza el archivo.

## Los pasos del día

1. **Plan del día** (`/ig-plan`): qué publicar hoy, formato y hora, y 5 cuentas con las que interactuar. Pregunta antes: ¿qué pasó ayer, qué métricas tienes? Si pega insights, usa `/ig-audit` primero.
2. **Idea y reel** (`/ig-reel`): una idea del plan a guion con 3 ganchos puntuados, texto en pantalla y guion cronometrado. Pasa el texto por `/ig-human` antes de mostrarlo.
2b. **Video** (`/ig-video`): con el guion aprobado, genera el vocero con HeyGen y lo edita con la plantilla de marca; entrega `_editado.mp4` y `_editado_sfx.mp4`. Nada se publica solo.
3. **Caption** (`/ig-caption`): caption linteado, máximo 5 hashtags, un solo llamado a la acción. Pasa por `/ig-human`.
4. **Stories** (`/ig-story`): secuencia del día con la historia que mueve a los DM.
5. **Interacción** (`/ig-comment`): 5 comentarios para cuentas del plan. Pídele al usuario que pegue los posts.
6. **Respuestas** (`/ig-reply` y `/ig-dm`): si el usuario pega comentarios o mensajes recibidos, redacta respuestas por prioridad.
7. **Cierre**: resume en 5 líneas lo que se entregó, qué debe publicar el usuario y a qué hora, y qué pegar mañana (métricas del reel de hoy).

## Una vez por semana (lunes o cuando lo pida)

- `/ig-viral` para el swipe file de la semana (necesita `yt-dlp`, ya instalado en el entorno; si falta: `pip install yt-dlp`).
- `/ig-repurpose` si hay un video, podcast o clase larga disponible.
- `/ig-audit` con los insights de la semana.

## Reglas

- No inventes cifras, resultados de estudiantes ni testimonios: usa solo lo de "Proof I can use" en voice.md.
- No prometas titulaciones, convalidaciones ni resultados sin confirmarlo.
- Cada texto que verá el público pasa por `/ig-human`.
- Si algo del voice.md cambia, actualízalo ahí mismo y dile al usuario qué cambiaste.
