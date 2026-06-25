# job-vacancy-evaluator

A free tool that helps you decide **"should I apply to this or not?"** — using your own criteria, not someone else's. Built on top of [Claude](https://claude.ai) (an AI assistant by Anthropic). You don't need to know how to code, and you don't need to know anything about AI to use it.

> 💡 **Why this exists:** Job hunting is exhausting, and it's easy to either apply to everything (wasting time) or freeze up second-guessing every posting. This tool turns "should I apply?" into a quick, consistent, written-down decision — based on what actually matters to *you*.

🇲🇽 *Si prefieres leer esto en español, ve directo a la sección [Español](#en-español) más abajo — todo el contenido está duplicado en ambos idiomas.*

---

## In English

### What this actually does

1. You tell Claude what matters to you when deciding whether a job (or freelance gig, or any opportunity) is worth applying to — things like industry, pay, remote vs. in-person, whatever you care about. This only happens once.
2. From then on, you paste a job posting and say "evaluate this", and Claude scores it against *your own* criteria — consistently, every time, no double-checking the math.
3. It tells you honestly whether it's worth applying, based on the cutoffs **you** set.
4. It keeps a running spreadsheet of everything you've evaluated, so you can track your job search like a small project instead of a pile of browser tabs.

You don't need to understand anything technical about how it works to use it — just talk to it like you would to a person helping you with your job search.

### What you need before starting

- A free [claude.ai](https://claude.ai) account (sign up with an email or Google account, no credit card needed for the free tier).
- That's it.

### Step-by-step installation

1. **Download** the file `job-vacancy-evaluator.skill` from this repository (look for it in the file list above, or in the "Releases" section if there is one).
2. Go to [claude.ai](https://claude.ai) and log in.
3. Click your profile picture/name (usually bottom-left or top-right, depending on whether you're on a phone or computer) → **Settings**.
4. Look for a section called **Customize** (sometimes labeled **Capabilities**) → click **Skills**.
5. Click the **"+"** button, then **"Create skill"**.
6. Upload the `job-vacancy-evaluator.skill` file you downloaded in step 1.
7. Still in Settings, make sure **"Code execution and file creation"** is turned ON. (This tool needs it to do the math and build your spreadsheet — without it, it won't work.)
8. That's it — you're done installing.

### How to use it

Open a new chat in Claude (it doesn't matter which one) and paste a job posting, then say something like:

> "Evaluate this job posting for me" / "¿Le aplico a esto?"

**The first time**, Claude will ask you a few simple questions to understand what you personally care about (industry, pay, remote work, whatever matters to you) — there's no wrong answer, and you can change your mind later. At the end, it will give you a small file to download. **Save that file somewhere you'll remember** — your downloads folder is fine. The next time you start a new chat and want to use this tool, just upload that file again so Claude remembers your preferences.

**Every time after that**, just paste a posting and ask for an evaluation. Claude will score it using your own criteria, tell you honestly whether it's worth applying, and offer to update your tracking spreadsheet.

### Frequently asked questions

**Do I need to know how to code?**
No. Not even a little. You just click buttons and have a normal conversation.

**Is my information shared with anyone?**
No. Your personal criteria file and your spreadsheet live only in your own Claude account — nothing is sent to this GitHub repository or to anyone else.

**Can I change my criteria later?**
Yes, anytime. Just tell Claude "I want to change how I score X" and it will update things for you.

**Does this cost money?**
The tool itself is free and open-source. Claude has a free tier that's enough to use this; if you use Claude a lot for other things too, you might eventually want a paid plan, but that's between you and Anthropic, not related to this project.

**I got stuck on a step. Now what?**
Open an issue on this GitHub repository describing where you got stuck, and someone will help.

### Privacy

This tool has no personal data baked into it. Every person who installs it goes through their own short setup conversation and gets their own private files. Nothing about you is stored here on GitHub.

### License

MIT — use it, change it, share it with anyone who might find it useful.

---

## En Español

### Qué hace en realidad

1. Le cuentas a Claude qué es importante para ti al decidir si un trabajo (o proyecto freelance, o cualquier oportunidad) vale la pena — cosas como industria, sueldo, si es remoto o presencial, lo que sea que te importe. Esto solo pasa una vez.
2. De ahí en adelante, pegas una vacante y le dices "evalúa esto", y Claude la califica con *tus propios* criterios — siempre igual, sin tener que revisar tú mismo si la cuenta está bien.
3. Te dice honestamente si vale la pena aplicar, según los límites que **tú mismo** definiste.
4. Lleva un Excel con todo lo que has evaluado, para que tu búsqueda de empleo se sienta como un proyecto organizado y no como un montón de pestañas abiertas en el navegador.

No necesitas entender nada técnico de cómo funciona para usarlo — solo habla con él como le hablarías a una persona que te está ayudando a buscar empleo.

### Qué necesitas antes de empezar

- Una cuenta gratuita en [claude.ai](https://claude.ai) (te registras con un correo o cuenta de Google, no necesitas tarjeta de crédito para la versión gratuita).
- Eso es todo.

### Instalación paso a paso

1. **Descarga** el archivo `job-vacancy-evaluator.skill` de este repositorio (búscalo en la lista de archivos arriba, o en la sección "Releases" si existe).
2. Ve a [claude.ai](https://claude.ai) e inicia sesión.
3. Click en tu foto de perfil/nombre (normalmente abajo a la izquierda o arriba a la derecha, según si usas celular o computadora) → **Settings**.
4. Busca una sección llamada **Customize** (a veces dice **Capabilities**) → click en **Skills**.
5. Click en el botón **"+"**, luego en **"Create skill"**.
6. Sube el archivo `job-vacancy-evaluator.skill` que descargaste en el paso 1.
7. Todavía en Settings, asegúrate de que **"Code execution and file creation"** esté **activado**. (La herramienta lo necesita para hacer las cuentas y crear tu Excel — sin esto, no va a funcionar.)
8. Listo — ya terminaste de instalarlo.

### Cómo usarlo

Abre un chat nuevo en Claude (no importa cuál) y pega una vacante, luego dile algo como:

> "Evalúa esta vacante para mi pipeline" / "¿Le aplico a esto?"

**La primera vez**, Claude te va a hacer unas preguntas sencillas para entender qué te importa a ti (industria, sueldo, si es remoto, lo que sea) — no hay respuesta incorrecta, y puedes cambiar de opinión después. Al final, te va a dar un archivo pequeño para descargar. **Guarda ese archivo en algún lugar donde lo recuerdes** — tu carpeta de descargas está bien. La próxima vez que abras un chat nuevo y quieras usar la herramienta, solo sube ese archivo de nuevo para que Claude recuerde tus preferencias.

**Cada vez después de eso**, solo pega una vacante y pide que la evalúe. Claude la va a calificar con tus propios criterios, te va a decir honestamente si vale la pena aplicar, y te va a ofrecer actualizar tu Excel de seguimiento.

### Preguntas frecuentes

**¿Necesito saber programar?**
No. Ni un poco. Solo das click en botones y tienes una conversación normal.

**¿Mi información se comparte con alguien?**
No. Tu archivo de criterios personales y tu Excel viven únicamente en tu propia cuenta de Claude — nada se envía a este repositorio de GitHub ni a nadie más.

**¿Puedo cambiar mis criterios después?**
Sí, cuando quieras. Solo dile a Claude "quiero cambiar cómo califico X" y él lo actualiza por ti.

**¿Esto cuesta dinero?**
La herramienta en sí es gratuita y de código abierto. Claude tiene una versión gratuita suficiente para usar esto; si usas Claude mucho para otras cosas, eventualmente podrías querer un plan de pago, pero eso es entre tú y Anthropic, no tiene que ver con este proyecto.

**Me atoré en un paso. ¿Ahora qué?**
Abre un "issue" en este repositorio de GitHub describiendo en dónde te atoraste, y alguien te va a ayudar.

### Privacidad

Esta herramienta no tiene ningún dato personal incluido. Cada persona que la instala tiene su propia conversación corta de configuración y obtiene sus propios archivos privados. Nada sobre ti se guarda aquí en GitHub.

### Licencia

MIT — úsala, modifícala, compártela con quien creas que le pueda servir.

---

## Repository structure / Estructura del repositorio

```
job-vacancy-evaluator/
├── SKILL.md                       # instructions Claude follows / instrucciones que sigue Claude
├── scripts/
│   ├── score_vacante.py           # generic scoring engine, bilingual / motor de scoring genérico, bilingüe
│   └── append_pipeline.py         # adds rows to your spreadsheet, bilingual / agrega filas a tu Excel, bilingüe
└── references/
    ├── config_template.json       # blank template of your personal rubric / plantilla vacía de tu rúbrica
    └── example_config.md          # fictional filled-in example / ejemplo ficticio lleno
```
