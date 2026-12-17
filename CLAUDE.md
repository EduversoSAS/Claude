# Instagram @iedigital

Este repositorio contiene el agente diario de Instagram.

- Para trabajar el día: di **"empecemos la rutina de hoy"** (skill `ig-daily`).
- Skills disponibles en `.claude/skills/`: ig-daily, ig-plan, ig-reel, ig-caption, ig-story,
  ig-video, ig-comment, ig-reply, ig-dm, ig-carousel, ig-profile, ig-repurpose, ig-viral, ig-audit, ig-human.
- La voz de la marca está en `.claude/instagram/voice.md`. Las skills la leen desde
  `~/.claude/instagram/voice.md`: `ig-daily` la copia ahí al empezar.
- Nada se publica solo. Las skills escriben; el usuario publica.
- Skills de terceros: `ig-*` vienen de https://github.com/Jakeschincariol/instagram-agent-skill (MIT).
