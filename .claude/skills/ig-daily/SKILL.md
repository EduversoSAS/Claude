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

## Método (el mismo de los videos de referencia, adaptado a @iedigital)

Orden lógico, de lo que ya funciona a lo que se publica: **1) encontrar lo que explotó, 2) convertirlo en guion, caption y carrusel con gancho probado, 3) planificar la semana, 4) responder.** Se adapta la estructura y el gancho, **nunca se copia el contenido de otra cuenta**: se traduce, se aterriza a los servicios de IEDigital y se pasa por las reglas de `voice.md` (usted, sin cifras inventadas, sin promesas de empleo).

### Parte A. Lunes o cuando se pida: la semana (una vez por semana)

A1. **Qué explotó** (`/ig-viral`): reels de cuentas parecidas en tamaño en español y también en inglés, francés o alemán, sobre educación virtual, validación del bachillerato (en inglés: GED, equivalencia de secundaria), técnicos y formación laboral. Para cada uno: multiplicador sobre su propia mediana, fórmula de gancho y por qué funcionó. Resultado: `swipe.md` con 5 a 8 ideas. Las cuentas se leen de forma manual o con las herramientas de Composio (búsqueda por hashtag, con costo que se avisa antes). Nunca se inicia sesión en Instagram en nombre del usuario.
A2. **Cómo nos fue** (`/ig-audit`): con los insights de la semana, qué repetir y qué dejar.
A3. **Plan de la semana** (`/ig-plan`): un post por día, 3 reels como mínimo, cada uno con tema, ángulo, formato y número de fórmula de gancho, tomando las ideas de A1. Incluye 5 a 10 cuentas con las que interactuar.

### Parte B. Cada día: producir

1. **Idea y reel** (`/ig-reel`): la idea del día según el plan. 3 ganchos puntuados, guion cronometrado y texto en pantalla. Pasa por `/ig-human`.
2. **Video** (`/ig-video`): con el guion aprobado, vocero HeyGen (o stock con voz en off) y edición de marca. Entrega `_editado.mp4` y `_editado_sfx.mp4`.
3. **Caption** (`/ig-caption`): linteado, máximo 5 hashtags, un solo llamado a la acción. Pasa por `/ig-human`.
4. **Carrusel** (`/ig-carousel`), cuando la idea sea de pasos o de lista: portada, texto por diapositiva y archivos 1080×1350 con la marca.
5. **Stories** (`/ig-story`): secuencia del día con la historia que mueve a los DM.
6. **Interacción** (`/ig-comment`): 5 comentarios para cuentas del plan. El usuario pega los posts.
7. **Respuestas** (`/ig-reply` y `/ig-dm`): si el usuario pega comentarios o mensajes, respuestas por prioridad.
8. **Cierre**: 5 líneas: qué se entregó, qué debe publicar el usuario y a qué hora, y qué pegar mañana (métricas del reel de hoy).

Si el usuario dice "empecemos la rutina de hoy" un día que no es lunes y no hay plan de la semana, ofrece primero la Parte A (o su versión corta: solo A1 sobre un tema) y luego sigue con la Parte B. Cada paso termina diciendo qué sigue.

## Reglas

- No inventes cifras, resultados de estudiantes ni testimonios: usa solo lo de "Proof I can use" en voice.md.
- No prometas titulaciones, convalidaciones ni resultados sin confirmarlo.
- Cada texto que verá el público pasa por `/ig-human`.
- Si algo del voice.md cambia, actualízalo ahí mismo y dile al usuario qué cambiaste.
