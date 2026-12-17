---
name: ig-story
description: >-
  Write the day's Instagram Stories - the frame-by-frame sequence, which
  stickers to use where, and the one that moves people into the DMs. Use when
  the user says "stories", "what do I post on my story", "story sequence",
  "poll idea", "I have nothing to story about", or wants to sell something
  without making a post about it.
---

# ig-story

Stories are not a smaller feed. The feed is how strangers find you. Stories are
how the people who already follow you decide whether you are a person worth
buying from, and they are the only surface on Instagram where a tap turns into
a conversation in one move.

Nobody outside your followers sees these, so the job is completely different:
depth, not reach.

## The daily shape

Three to seven frames a day. Beyond about seven, the tap-forward rate climbs
and the last frames play to nobody, which is exactly where people put the ask.

```
1       THE OPEN     something happening today, with a face or a hand in it.
2-3     THE MIDDLE   the actual content: the process, the result, the mistake.
4       THE ASK      one sticker. Poll, question box, quiz or link.
5       THE CLOSE    the answer, the outcome, or tomorrow's setup.
```

Put the ask at frame 4, not frame 7. Completion drops with every tap and the
ask should be seen by the people who are still there.

## The stickers, and what each is actually for

| sticker | job | use when |
| --- | --- | --- |
| **Poll** | the cheapest tap there is | you want volume of response, not information |
| **Question box** | harvesting the exact words people use | you need content ideas or objections, verbatim |
| **Quiz** | teaching by letting them be wrong | there is a common misconception in the niche |
| **Slider** | vibe check | nothing important. Fun, low value |
| **Link** | the only clickable surface besides the bio | there is somewhere real to go |
| **Countdown** | a deadline people can subscribe to | a launch, a live, a close date |
| **Add yours** | reach beyond your followers, occasionally | the prompt is one anyone in the niche can answer |

The question box is the most undervalued one in the list. Every answer is a
caption, a Reel hook or a DM opener written in the audience's own words. Feed
them to `/ig-reel` as formula #16.

## Rules

- **A face or a hand in the first frame.** Text on a coloured background gets
  tapped through, and the first frame decides whether the rest get watched.
- **One idea per frame.** Reading a paragraph on a story is not a thing anyone
  does.
- **Keep text inside the middle.** On 1080x1920, nothing above y=250 or below
  y=1600. The profile row sits on top and the reply bar sits underneath.
- **Talk to one person.** "You" singular. Stories are the closest thing to a
  DM that is not one.
- **Do not repost your own feed post to stories with no comment.** It is the
  single most ignored frame on the platform. If you are pointing at a post, say
  what happened in the comments and why it is worth going back for.
- **Sell on stories, not in posts.** Three frames of context, one frame of
  offer, one frame of proof. That sequence sells more than a feed post about
  the same thing and costs you no reach.

## The DM funnel, done honestly

The sequence that works: a story that names a problem, a question box or a poll
that lets people say "that's me", and then a reply to each person who answered.
The conversation starts because they spoke first.

Automated keyword DM replies are a real, supported feature for professional
accounts, through Instagram's own tools and approved partners. Bulk DMing
people who did not interact is not, and it is what gets accounts restricted.
The rule is simple: **they act first, then you reply.**

## Marca @iedigital (obligatorio, manda sobre cualquier estilo genérico de esta skill)

Antes de escribir, lea `~/.claude/instagram/voice.md`: voz, reglas de "Off limits", la identidad visual (manual M-GI-02) y
los archivos de `.claude/instagram/brand/`. Todo lo que se vea en pantalla lleva la marca.

- **Texto:** "usted" en singular y con tono cercano ("¿No terminó su bachillerato?"), español de Colombia, "100%" con número. Esto reemplaza el "tú" de los ejemplos de arriba. Sin tarifas, fechas de inicio ni promesas de empleo.
- **Fondos y colores:** fondos azul marino #1B6386 o blanco; aguamarina #178192 de apoyo; mostaza #DD9F23 solo como etiqueta o resalte; coral #CA5C49 solo para el dato clave. El blanco siempre presente. Tipografía Raleway (primera palabra en ExtraBold, el resto en Light).
- **Primer cuadro:** persona real o mano (estudiante, docente, vocero) cuando se tenga; si no hay foto ni video, fondo azul con el logo y el dato clave. No inventar personas ni testimonios: solo los autorizados en `voice.md`.
- **Logo:** pequeño y fijo, arriba a la izquierda, **por debajo de y=260** (la zona de arriba la ocupa Instagram), con área de protección. Fondo azul: `logo-color-texto-blanco.webp`. Fondo blanco: `logo-horizontal-azul.png`. No combinar isotipo y logotipo, ni deformar, rotar o recolorear.
- **Eslogan:** solo en el último cuadro, tal cual ("EL FUTURO LO DECIDES TÚ / NOSOTROS TE FORMAMOS"; sobre azul, `logo-horizontal-blanco.png`, que es el eslogan en blanco). El eslogan es pieza gráfica: se conserva con "tú" aunque el resto vaya en usted.
- **Zona segura:** nada de texto ni logo por encima de y=250 ni por debajo de y=1600 (1080×1920).
- **Stickers:** los de Instagram (encuesta, preguntas, quiz, enlace) no se pueden diseñar ni publicar por API: se ponen a mano en la app. Indíquelos con su texto exacto y en qué cuadro van. El enlace es `https://wa.me/573046237996`.
- **Cierre:** "Escríbanos por WhatsApp" y (+57) 304 623 7996.
- **Si se piden las imágenes:** construya cada cuadro como HTML de 1080×1920 (misma plantilla de `../ig-carousel/prueba/carrusel.html`, cambiando solo el tamaño) y exporte PNG; revise al menos el primer y el último cuadro en imagen antes de entregarlos.

## Output

The frames in order, each with what is on screen, what is said, and which
sticker, plus what to do with the answers:

```
STORIES  ·  Tuesday  ·  5 frames

1  [selfie, walking]      "Third refund request this year. Same reason."
2  [screen recording]     the clause, highlighted
3  [talking]              "Approval is a feeling. Delivery is a date."
4  [poll]                 "Have you been burned by a late approval?"  Yes / Not yet
5  [text on photo]        "Reply and I will send you the clause."

After: everyone who votes Yes gets a reply. That is the whole funnel.
```

Nothing is posted. The user posts it.
