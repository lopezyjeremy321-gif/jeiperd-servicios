"""Sitio de servicios de Jeiperd Solutions (oleada 1): portada EN/ES + 6 páginas de oferta EN/ES.
Uso: python scripts/build_site.py"""
import json
import shutil
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
BASE = "https://jeiperd-servicios.vercel.app"
CAL = "https://cal.com/viralclip-studio/15min"
MAIL = "jeremy@jeiperdservices.com"
TEXTOS = json.loads((ROOT / "seo" / "textos.json").read_text(encoding="utf-8"))
SAME = ["https://www.upwork.com/freelancers/~01bc45488b89bdf9de", "https://contra.com/jeremy_lopez_fjmg9qks", "https://github.com/lopezyjeremy321-gif"]

OFFERS = [
    {"id": "dmarc", "detail": "https://n01-dmarc-llave-en-mano.vercel.app/", "slug": {"en": "dmarc", "es": "dmarc"}, "code": "N1", "min": 400, "monthly": 49,
     "demo": "https://pp02-dmarc-lab.vercel.app", "repo": "https://github.com/lopezyjeremy321-gif/pp02-dmarc-lab",
     "en": {"tag": "Email security", "name": "DMARC setup to p=reject without losing legitimate email",
            "short": "Stop people sending email in your name. Every legitimate sender found and fixed first.",
            "problem": ("Since 2024, Google and Yahoo require SPF, DKIM and DMARC from bulk senders; domains left at p=none can still be spoofed for fake invoices.", "https://support.google.com/a/answer/81126"),
            "includes": ["Read your DMARC aggregate reports and list every service that sends as you", "Fix SPF and DKIM for each legitimate sender", "Staged plan: quarantine 25% → 100% → reject, with the exact DNS record for each step", "Rollback plan at every stage", "Monthly report: new senders, spoofing attempts, alignment rate"],
            "steps": ["Turn on reports (one DNS record) and read 1–2 weeks of data", "Fix the senders that would break", "Tighten the policy in stages, only when the data says it is safe", "Monthly monitoring"],
            "price_note": "setup · then monitoring", "time": "2–6 weeks (staged on purpose)",
            "faq": [("Will my email stop working?", "Not if it is done in stages. Each step only goes ahead when at least 98% of legitimate mail is aligned for 14 days, and each step has a rollback."),
                    ("Do you need my DNS password?", "No. You or your IT provider apply the records I give you, or you give me a limited DNS role you can revoke.")]},
     "es": {"tag": "Seguridad de correo", "name": "Configurar DMARC a p=reject sin perder correo legítimo",
            "short": "Que nadie más pueda enviar correo en tu nombre. Primero se encuentra y corrige a cada remitente legítimo.",
            "problem": ("Desde 2024 Google y Yahoo exigen SPF, DKIM y DMARC a los remitentes masivos; un dominio en p=none sigue siendo suplantable para facturas falsas.", "https://support.google.com/a/answer/81126"),
            "includes": ["Lectura de tus reportes DMARC y lista de cada servicio que envía en tu nombre", "Corrección de SPF y DKIM de cada remitente legítimo", "Plan por etapas: cuarentena 25 % → 100 % → rechazo, con el registro DNS exacto de cada paso", "Plan de vuelta atrás en cada etapa", "Informe mensual: remitentes nuevos, intentos de suplantación y alineación"],
            "steps": ["Activar los reportes (un registro DNS) y leer 1–2 semanas de datos", "Corregir los remitentes que se romperían", "Endurecer la política por etapas, solo cuando los datos lo permiten", "Monitoreo mensual"],
            "price_note": "montaje · después monitoreo", "time": "2–6 semanas (por etapas, a propósito)",
            "faq": [("¿Se me va a caer el correo?", "No si se hace por etapas. Cada paso solo avanza cuando al menos el 98 % del correo legítimo está alineado durante 14 días, y cada paso tiene vuelta atrás."),
                    ("¿Necesitas la clave de mi DNS?", "No. Tú o tu proveedor aplican los registros que te doy, o me das un rol limitado de DNS que puedes quitar cuando quieras.")]}},
    {"id": "accessibility", "detail": "https://n02-accesibilidad-ecommerce.vercel.app/", "slug": {"en": "accessibility", "es": "accesibilidad"}, "code": "N2", "min": 1500, "monthly": 150,
     "demo": "https://pp01-wcag-auditor.vercel.app", "repo": "https://github.com/lopezyjeremy321-gif/pp01-auditor-accesibilidad",
     "en": {"tag": "Web accessibility", "name": "WCAG 2.2 AA audit and fixes for online stores",
            "short": "Find the barriers that lock customers out, fix them in code, and keep them from coming back.",
            "problem": ("UsableNet counted 5,114 digital accessibility lawsuits in the US in 2025, most against companies under $25M in revenue. Overlay widgets are not a fix.", "https://info.usablenet.com/2025-year-end-digital-accessibility-lawsuit-report-plain-text"),
            "includes": ["Automated + manual audit of your key templates and their states (menu, cart, checkout, forms)", "Report in English and Spanish: each issue with screenshot, WCAG criterion and code fix", "Fixes applied or handed to your developer", "Retest with a dated report", "Monthly regression scan"],
            "steps": ["Scope the templates that matter (home, product, cart, checkout)", "Audit with tools, keyboard and screen readers", "Fix and retest", "Monitor monthly"],
            "price_note": "audit + fixes · then monitoring", "time": "1–3 weeks",
            "faq": [("Will this make me 'ADA compliant'?", "No one can honestly certify that. You get documented conformance findings at a point in time, fixes and a retest. That is documented evidence of good faith."),
                    ("I already have an accessibility widget.", "Overlays do not fix the code. Keep or remove it, but fix the underlying issues.")]},
     "es": {"tag": "Accesibilidad web", "name": "Auditoría y corrección WCAG 2.2 AA para tiendas en línea",
            "short": "Encontrar las barreras que dejan fuera a tus clientes, corregirlas en el código y evitar que vuelvan.",
            "problem": ("UsableNet contó 5.114 demandas de accesibilidad digital en EE. UU. en 2025, la mayoría contra empresas con menos de $25M de facturación. Los overlays no son la solución.", "https://info.usablenet.com/2025-year-end-digital-accessibility-lawsuit-report-plain-text"),
            "includes": ["Auditoría automática + manual de tus plantillas clave y sus estados (menú, carrito, pago, formularios)", "Informe en español e inglés: cada problema con captura, criterio WCAG y arreglo en código", "Correcciones aplicadas o entregadas a tu desarrollador", "Re-prueba con informe fechado", "Escaneo mensual de regresiones"],
            "steps": ["Definir las plantillas que importan (inicio, producto, carrito, pago)", "Auditar con herramientas, teclado y lectores de pantalla", "Corregir y volver a probar", "Monitoreo mensual"],
            "price_note": "auditoría + correcciones · después monitoreo", "time": "1–3 semanas",
            "faq": [("¿Con esto quedo 'cumpliendo la ADA'?", "Nadie puede certificarlo con honestidad. Recibes hallazgos documentados en una fecha, correcciones y una re-prueba: evidencia documentada de buena fe."),
                    ("Ya tengo un widget de accesibilidad.", "Los overlays no corrigen el código. Mantenlo o quítalo, pero corrige los problemas de fondo.")]}},
    {"id": "msp", "detail": "https://n03-tecnico-marca-blanca-msp.vercel.app/", "slug": {"en": "msp-white-label", "es": "msp-marca-blanca"}, "code": "N3", "min": 40, "monthly": None, "unit_en": "/hour", "unit_es": "/hora",
     "demo": "https://pp11-vigia-externo.vercel.app", "repo": "https://github.com/lopezyjeremy321-gif/pp11-vigia-externo",
     "en": {"tag": "For IT providers (MSPs)", "name": "White-label technician and passive security reports",
            "short": "Extra hands for your client base, under your brand: L1/L2 support, DMARC, and monthly external-risk reports.",
            "problem": ("Verizon's 2025 DBIR found ransomware in 88% of the small-business breaches it analyzed; most small clients never see what is exposed until it is used.", "https://www.verizon.com/business/resources/infographics/2025-dbir-smb-snapshot.pdf"),
            "includes": ["Remote L1/L2 tickets in English and Spanish, UTC-4", "DMARC rollouts for your clients", "Monthly passive attack-surface report per client, with your logo", "Plain-language explanations your clients actually read", "Work only with written authorization from each domain owner"],
            "steps": ["15-minute call: your stack and ticket flow", "Trial: 5 hours or 3 client reports", "Monthly retainer or hourly"],
            "price_note": "hourly · 20-hour block $750 · retainer from $1,500/month", "time": "Start within a week",
            "faq": [("Will your name appear to my clients?", "No. Reports and emails go out under your brand."),
                    ("Do you scan aggressively?", "No. Passive checks only (public certificate logs, DNS, one visit per site) and only with the owner's written authorization.")]},
     "es": {"tag": "Para proveedores de TI (MSP)", "name": "Técnico de marca blanca e informes de seguridad pasiva",
            "short": "Manos extra para tu cartera, con tu marca: soporte N1/N2, DMARC e informes mensuales de riesgo externo.",
            "problem": ("El DBIR 2025 de Verizon encontró ransomware en el 88 % de las brechas de pymes analizadas; la mayoría no ve lo que tiene expuesto hasta que lo usan.", "https://www.verizon.com/business/resources/infographics/2025-dbir-smb-snapshot.pdf"),
            "includes": ["Tickets remotos N1/N2 en español e inglés, UTC-4", "Implantación de DMARC para tus clientes", "Informe mensual de superficie de ataque por cliente, con tu logo", "Explicaciones en lenguaje llano que tus clientes sí leen", "Trabajo solo con autorización escrita de cada dueño de dominio"],
            "steps": ["Llamada de 15 minutos: tu stack y tu flujo de tickets", "Prueba: 5 horas o 3 informes de clientes", "Retainer mensual o por hora"],
            "price_note": "por hora · bloque de 20 h $750 · retainer desde $1.500/mes", "time": "Empiezo en una semana",
            "faq": [("¿Mi cliente verá tu nombre?", "No. Los informes y correos salen con tu marca."),
                    ("¿Escaneas de forma agresiva?", "No. Solo comprobaciones pasivas (registros públicos de certificados, DNS, una visita por sitio) y con autorización escrita del dueño.")]}},
    {"id": "care", "detail": "https://n09-plan-cuidado-web.vercel.app/", "slug": {"en": "care-plan", "es": "plan-de-cuidado"}, "code": "N9", "min": 150, "monthly": 79,
     "demo": "https://pp01-wcag-auditor.vercel.app/informe/despues/en.html", "repo": None,
     "en": {"tag": "Monthly", "name": "Website care plan: tested backups, safe updates and weekly checks",
            "short": "Tested backups, staged updates with rollback and weekly accessibility and security checks, so every change stays safe.",
            "problem": ("Accessibility and security drift: a new plugin, banner or page brings old problems back. A monthly check catches them before a customer or an attacker does.", None),
            "includes": ["Daily off-server backups, with one restore tested every month", "Updates in a staging copy first, with automatic rollback", "Weekly automated accessibility scan (axe, WCAG 2.2 AA) and passive security checks: certificates, headers, DMARC", "Uptime and TLS alerts", "Monthly one-page report in English or Spanish, and 30 minutes to 4 hours of small changes depending on the plan"],
            "steps": ["Setup ($150 once): backups, staging, monitoring and first report", "Weekly checks and monthly report", "Cancel month to month with 30 days' notice"],
            "price_note": "setup · then $79–199/month", "time": "Live in 3 days",
            "faq": [("What counts as a small change?", "Basic includes 30 minutes a month, Plus 2 hours and Pro 4 hours: alt text, contrast, labels, small edits. Bigger work is quoted first."),
                    ("Can I cancel?", "Yes, month to month with 30 days' notice.")]},
     "es": {"tag": "Mensual", "name": "Plan de cuidado web: copias probadas, actualizaciones seguras y revisiones semanales",
            "short": "Copias probadas, actualizaciones con vuelta atrás y revisiones semanales de accesibilidad y seguridad, para que cada cambio sea seguro.",
            "problem": ("La accesibilidad y la seguridad se deterioran: un plugin, un banner o una página nueva traen problemas de vuelta. Una revisión mensual los detecta antes que un cliente o un atacante.", None),
            "includes": ["Copias diarias fuera del servidor, con una restauración probada cada mes", "Actualizaciones primero en una copia de pruebas, con vuelta atrás automática", "Escaneo semanal automático de accesibilidad (axe, WCAG 2.2 AA) y revisión pasiva de seguridad: TLS, cabeceras, DMARC", "Alertas de caída y de vencimiento de TLS", "Informe mensual de una página en español o inglés, y de 30 minutos a 4 horas de cambios pequeños según el plan"],
            "steps": ["Montaje ($150 una vez): copias, copia de pruebas, monitoreo y primer informe", "Revisiones semanales e informe mensual", "Cancelas mes a mes con 30 días de aviso"],
            "price_note": "montaje · después $79–199/mes", "time": "Activo en 3 días",
            "faq": [("¿Qué cuenta como cambio pequeño?", "Básico incluye 30 minutos al mes, Plus 2 horas y Pro 4 horas: textos alternativos, contraste, etiquetas, ediciones pequeñas. Lo grande se cotiza antes."),
                    ("¿Puedo cancelar?", "Sí, mes a mes con 30 días de aviso.")]}},
    {"id": "shielded", "detail": "https://n18-web-blindada-abogados.vercel.app/", "slug": {"en": "shielded-website", "es": "web-blindada"}, "code": "N18", "min": 600, "monthly": 149,
     "demo": "https://pp20-web-blindada.vercel.app/demo/ceiba/", "repo": "https://github.com/lopezyjeremy321-gif/pp20-web-blindada",
     "en": {"tag": "Law offices & contractors", "name": "Bilingual websites for law offices and contractors",
            "short": "For immigration and injury attorneys and contractors serving Spanish-speaking clients in the US.",
            "problem": ("Attorney advertising rules apply to websites, privacy laws expect consent before tracking, and Spanish-speaking clients deserve the same information, not a machine translation.", None),
            "includes": ["Native Spanish + English site meeting WCAG 2.2 AA", "Consent Mode v2 banner that honors Global Privacy Control", "Intake form with server-side validation and replies approved by a person", "Attorney advertising checklist reviewed with the responsible attorney", "Structured data and Google Business Profile guide"],
            "steps": ["Content and checklist call", "Build and review in both languages", "Launch with measured checks (accessibility, consent, form)", "Care plan"],
            "price_note": "setup · then $149/month care", "time": "2–3 weeks",
            "faq": [("Is this legal advice?", "No. The checklist is reviewed with your responsible attorney before launch."),
                    ("Who writes the Spanish?", "I do, as a native speaker; your team approves it.")]},
     "es": {"tag": "Despachos y contratistas", "name": "Web bilingüe para despachos de abogados y contratistas",
            "short": "Para abogados de inmigración y lesiones y contratistas que atienden a clientes en español en EE. UU.",
            "problem": ("Las reglas de publicidad de abogados aplican a la web, las leyes de privacidad esperan consentimiento antes de rastrear, y los clientes en español merecen la misma información, no una traducción automática.", None),
            "includes": ["Sitio en español nativo e inglés que cumple WCAG 2.2 AA", "Banner con Consent Mode v2 que respeta Global Privacy Control", "Formulario con validación en el servidor y respuestas aprobadas por una persona", "Lista de publicidad de abogados revisada con el abogado responsable", "Datos estructurados y guía del perfil de Google"],
            "steps": ["Llamada de contenido y lista de control", "Construcción y revisión en ambos idiomas", "Lanzamiento con pruebas medidas (accesibilidad, consentimiento, formulario)", "Plan de cuidado"],
            "price_note": "montaje · después $149/mes de cuidado", "time": "2–3 semanas",
            "faq": [("¿Esto es asesoría legal?", "No. La lista se revisa con tu abogado responsable antes de publicar."),
                    ("¿Quién escribe el español?", "Yo, como hablante nativo; tu equipo lo aprueba.")]}},
    {"id": "automation", "detail": "https://n19-automatizacion-correo-n8n.vercel.app/", "slug": {"en": "email-automation", "es": "automatizacion-de-correo"}, "code": "N19", "min": 500, "monthly": 150,
     "demo": "https://pp16-triaje-correo.vercel.app/demo/", "repo": "https://github.com/lopezyjeremy321-gif/pp16-triaje-correo",
     "en": {"tag": "AI automation", "name": "Email triage with human approval, and Zapier → n8n migration",
            "short": "Your inbox sorted every morning with drafts ready; nothing is sent without you. Or move your Zaps to your own server.",
            "problem": ("Gartner expects over 40% of agentic AI projects to be cancelled by the end of 2027, often for weak risk controls. Human approval is the control.", "https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027"),
            "includes": ["Gmail or Microsoft 365 with minimal permissions", "Categories, extracted details and drafts that cite your own answers", "Approval queue: approve, edit or reject; editing requires re-approval", "Accuracy measured on your own emails before go-live", "Optional: self-hosted n8n on a hardened server with encrypted backups"],
            "steps": ["Map your email or your Zaps", "Build and measure on your data", "One week in parallel", "Maintenance plan"],
            "price_note": "setup · then $150–400/month", "time": "1–2 weeks (n8n migration 2–3)",
            "faq": [("Can the AI send emails on its own?", "No. Sending goes through one function that requires a person's approval of the exact text."),
                    ("Is n8n always cheaper than Zapier?", "No. With a small Zapier bill it may not pay off; the calculator in the demo shows the break-even honestly.")]},
     "es": {"tag": "Automatización con IA", "name": "Triaje de correo con aprobación humana y migración de Zapier a n8n",
            "short": "Tu bandeja ordenada cada mañana con borradores listos; nada sale sin ti. O pasa tus Zaps a tu propio servidor.",
            "problem": ("Gartner prevé que más del 40 % de los proyectos de IA agéntica se cancelarán antes de fines de 2027, a menudo por falta de controles de riesgo. La aprobación humana es el control.", "https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027"),
            "includes": ["Gmail o Microsoft 365 con permisos mínimos", "Categorías, datos extraídos y borradores que citan tus propias respuestas", "Cola de aprobación: aprobar, editar o rechazar; editar exige volver a aprobar", "Precisión medida con tus propios correos antes de activar", "Opcional: n8n en tu propio servidor endurecido, con copias cifradas"],
            "steps": ["Mapear tu correo o tus Zaps", "Construir y medir con tus datos", "Una semana en paralelo", "Plan de mantenimiento"],
            "price_note": "montaje · después $150–400/mes", "time": "1–2 semanas (migración n8n 2–3)",
            "faq": [("¿La IA puede enviar correos sola?", "No. El envío pasa por una única función que exige la aprobación de una persona del texto exacto."),
                    ("¿n8n siempre sale más barato que Zapier?", "No. Con una factura pequeña de Zapier puede no compensar; la calculadora del demo muestra el punto de equilibrio con honestidad.")]}},
    {"id": "llm", "slug": {"en": "llm-security-audit", "es": "auditoria-seguridad-llm"}, "code": "N6", "min": 1500, "monthly": None,
     "demo": "https://pp03-auditoria-llm.vercel.app", "repo": "https://github.com/lopezyjeremy321-gif/pp03-auditoria-llm",
     "detail": "https://n06-auditoria-llm-precio-fijo.vercel.app/llm-audit/",
     "en": {"tag": "AI security", "name": "LLM security audit at a fixed price, for chatbots and RAG apps",
            "short": "Can someone talk your AI assistant into leaking data, and does it answer customers correctly? Tested in staging, in English and Spanish, with code fixes.",
            "problem": ("Prompt injection is #1 in the OWASP Top 10 for LLM Applications 2025; a chatbot connected to your documents or tools can be talked into leaking data or taking actions.", "https://genai.owasp.org/llm-top-10/"),
            "includes": ["Security suite mapped to the OWASP Top 10 for LLM Applications 2025, in English and Spanish", "Every test has a deterministic check (a canary string, an email in the outbox), not a second model grading the first", "Accuracy test with 40–200 questions from your real users", "EU AI Act Art. 50 check: AI notice and auditable log", "Report with reproduction, severity and a code fix for each finding; re-test from the Standard tier"],
            "steps": ["Signed authorization and scope letter", "Tests in your staging environment with test data, never production", "Report and remediation plan", "Re-test after you fix"],
            "price_note": "fixed price: Basic $1,500 · Standard $3,000 · Complete $5,000", "time": "1–3 weeks depending on tier",
            "faq": [("Do you test production?", "No. Only a staging environment with fictitious or test data, and only after the authorization letter is signed."),
                    ("Can you promise no vulnerabilities remain?", "No. The report documents what was tested and when. Nobody can honestly promise more.")]},
     "es": {"tag": "Seguridad de IA", "name": "Auditoría de seguridad LLM a precio fijo para chatbots y apps RAG",
            "short": "¿Se puede convencer a tu asistente de IA de filtrar datos? ¿Responde bien a tus clientes? Pruebas en staging, en español e inglés, con arreglos en código.",
            "problem": ("La inyección de prompts es el riesgo n.º 1 del OWASP Top 10 para aplicaciones LLM 2025: un chatbot conectado a tus documentos o herramientas puede ser convencido de filtrar datos o actuar.", "https://genai.owasp.org/llm-top-10/"),
            "includes": ["Batería de seguridad según el OWASP Top 10 para aplicaciones LLM 2025, en español e inglés", "Cada prueba tiene una comprobación determinista (una cadena testigo, un correo en la bandeja de salida), no otro modelo calificando al primero", "Prueba de exactitud con 40–200 preguntas de tus usuarios reales", "Revisión del art. 50 de la Ley de IA de la UE: aviso de IA y registro auditable", "Informe con reproducción, gravedad y arreglo en código de cada hallazgo; re-prueba desde el nivel Estándar"],
            "steps": ["Carta de autorización y alcance firmada", "Pruebas en tu entorno de staging con datos de prueba, nunca en producción", "Informe y plan de corrección", "Re-prueba cuando corrijas"],
            "price_note": "precio fijo: Básico $1.500 · Estándar $3.000 · Completo $5.000", "time": "1–3 semanas según el nivel",
            "faq": [("¿Pruebas en producción?", "No. Solo en un entorno de staging con datos ficticios o de prueba, y solo después de firmar la carta de autorización."),
                    ("¿Puedes prometer que no queda ninguna vulnerabilidad?", "No. El informe documenta qué se probó y cuándo. Nadie puede prometer más con honestidad.")]}},
]

UI = {
    "en": {"skip": "Skip to content", "theme": "Dark / light", "other": "Español", "services": "Services", "book": "Book 15 min",
           "h1": "Email security, web accessibility and AI automation for small businesses",
           "lede": "In English and Spanish, I fix what costs you customers or exposes you: spoofable email, inaccessible stores, risky automations. Every claim is measured, and every demo is public.",
           "proof": [("40/40", "seeded accessibility barriers detected in my audit demo"), ("0", "emails sent without human approval in the triage demo"), ("15/15", "seeded risks found by the passive monitor")],
           "offers_h": "What I do", "how_h": "How I work", "how": ["I measure before I promise: every demo publishes its measured numbers, including the bad ones.", "No certificates or guarantees I cannot back: you get documented findings, fixes and retests.", "Human approval for anything an AI or an automation sends.", "Native Spanish, working English, UTC-4 (overlaps US East)."],
           "about_h": "About", "about": "Jeremy López, Santo Domingo, Dominican Republic. Independent since 2023; before that, technical specialist at Jetragua (2022–2023). Python, Node.js, Linux, Docker, AWS. Every project below has a public demo and its source code.",
           "from": "from", "includes": "What is included", "how_it": "How it works", "time": "Timeline", "demo": "See the live demo", "code": "Source code", "faq": "Questions", "why": "Why it matters", "source": "Source",
           "talk": "Talk about your case", "talk_t": "15 minutes, no commitment. Or write to", "back": "All services", "foot": "Prices are starting points; each project is quoted in writing before any work."},
    "es": {"skip": "Saltar al contenido", "theme": "Oscuro / claro", "other": "English", "services": "Servicios", "book": "Agenda 15 min",
           "h1": "Seguridad de correo, accesibilidad web y automatización con IA para pymes",
           "lede": "En español e inglés, arreglo lo que te cuesta clientes o te expone: correo suplantable, tiendas inaccesibles, automatizaciones riesgosas. Cada afirmación está medida y cada demo es pública.",
           "proof": [("40/40", "barreras de accesibilidad sembradas detectadas en mi demo de auditoría"), ("0", "correos enviados sin aprobación humana en el demo de triaje"), ("15/15", "riesgos sembrados encontrados por el monitor pasivo")],
           "offers_h": "Qué hago", "how_h": "Cómo trabajo", "how": ["Mido antes de prometer: cada demo publica sus cifras medidas, también las malas.", "Nada de certificados ni garantías que no pueda respaldar: hallazgos documentados, correcciones y re-pruebas.", "Aprobación humana para todo lo que envía una IA o una automatización.", "Español nativo, inglés de trabajo, UTC-4 (coincide con el este de EE. UU.)."],
           "about_h": "Sobre mí", "about": "Jeremy López, Santo Domingo, República Dominicana. Independiente desde 2023; antes, especialista técnico en Jetragua (2022–2023). Python, Node.js, Linux, Docker, AWS. Cada servicio tiene un demo público y su código fuente.",
           "from": "desde", "includes": "Qué incluye", "how_it": "Cómo funciona", "time": "Plazo", "demo": "Ver el demo en vivo", "code": "Código fuente", "faq": "Preguntas", "why": "Por qué importa", "source": "Fuente",
           "talk": "Hablemos de tu caso", "talk_t": "15 minutos, sin compromiso. O escribe a", "back": "Todos los servicios", "foot": "Los precios son de partida; cada proyecto se cotiza por escrito antes de empezar."},
}


def path_of(o, lang):
    return ("/es/" if lang == "es" else "/") + o["slug"][lang] + "/"


def price_html(o, lang):
    t = UI[lang]
    unit = o.get("unit_" + lang, "")
    p = f'{t["from"]} <b>${o["min"]:,}</b>{unit}'
    if o.get("monthly"):
        p += f' + ${o["monthly"]}/{"mes" if lang == "es" else "mo"}'
    return p


def shell(lang, path, alt, title, desc, body, jsonld):
    t = UI[lang]
    home = "/es/" if lang == "es" else "/"
    ld = "".join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in jsonld)
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{BASE}{path}"><link rel="alternate" hreflang="{'en' if lang == 'es' else 'es'}" href="{BASE}{alt}"><link rel="alternate" hreflang="{lang}" href="{BASE}{path}">
<meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}"><meta property="og:url" content="{BASE}{path}"><meta property="og:type" content="website">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="preload" href="/fonts/Archivo-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/site.css"><script src="/theme.js" defer></script>{ld}</head>
<body><a class="skip" href="#main">{t['skip']}</a>
<header class="wrap top"><a class="brand" href="{home}"><span class="mk" aria-hidden="true">J</span>Jeiperd Solutions</a>
<nav aria-label="{'Principal' if lang == 'es' else 'Main'}"><a href="{home}#servicios">{t['services']}</a><a href="{alt}" lang="{'en' if lang == 'es' else 'es'}">{t['other']}</a><button class="theme-btn" id="theme" type="button">{t['theme']}</button><a href="{CAL}">{t['book']}</a></nav></header>
<main id="main" class="wrap">{body}</main>
<footer class="wrap"><div class="row"><span>Jeiperd Solutions · Jeremy López</span><a href="{DIR_PATH[lang]}">{'Todos los servicios' if lang == 'es' else 'All services'}</a><a href="mailto:{MAIL}">{MAIL}</a><a href="https://wa.me/18094058523" rel="noopener">WhatsApp</a><a href="/privacidad/">{"Privacidad" if lang == "es" else "Privacy"}</a><a href="/terminos/">{"Términos" if lang == "es" else "Terms"}</a><a href="{SAME[0]}">Upwork</a><a href="{SAME[1]}">Contra</a><a href="{SAME[2]}">GitHub</a></div><p>{t['foot']}</p></footer></body></html>"""


def org_ld(lang):
    return {"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Jeiperd Solutions", "url": BASE + ("/es/" if lang == "es" else "/"),
            "email": MAIL, "areaServed": ["US", "ES", "DO"], "availableLanguage": ["en", "es"], "founder": {"@type": "Person", "name": "Jeremy López"}, "sameAs": SAME,
            "hasOfferCatalog": {"@type": "OfferCatalog", "name": UI[lang]["services"], "itemListElement": [
                {"@type": "Offer", "url": BASE + path_of(o, lang), "price": o["min"], "priceCurrency": "USD",
                 "itemOffered": {"@type": "Service", "name": o[lang]["name"], "description": o[lang]["short"]}} for o in OFFERS]}}


def home(lang):
    t = UI[lang]
    proof = "".join(f"<li><b>{a}</b> {escape(b)}</li>" for a, b in t["proof"])
    cards = "".join(f'<li class="offer"><span class="tag">{escape(o[lang]["tag"])}</span><h3><a href="{path_of(o, lang)}">{escape(o[lang]["name"])}</a></h3>'
                    f'<p>{escape(o[lang]["short"])}</p><p class="price">{price_html(o, lang)}</p></li>' for o in OFFERS)
    how = "".join(f"<li>{escape(x)}</li>" for x in t["how"])
    body = (f'<div class="hero"><div><h1>{escape(t["h1"])}</h1><p class="lede">{escape(t["lede"])}</p>'
            f'<div class="actions"><a class="btn" href="{CAL}">{t["book"]}</a><a class="btn ghost" href="#servicios">{t["services"]}</a></div></div><ul class="proof">{proof}</ul></div>'
            f'<section id="servicios" aria-labelledby="off"><h2 id="off">{t["offers_h"]}</h2><ul class="offers">{cards}</ul><p><a href="{DIR_PATH[lang]}">{"Ver todos los servicios y casos" if lang == "es" else "See all services and case studies"}</a></p></section>'
            f'<section aria-labelledby="hw"><div class="cols"><div><h2 id="hw">{t["how_h"]}</h2><ul class="checks">{how}</ul></div>'
            f'<div><h2>{t["about_h"]}</h2><p>{escape(t["about"])}</p></div></div></section>'
            f'<section aria-labelledby="tk"><h2 id="tk">{t["talk"]}</h2><p>{t["talk_t"]} <a href="mailto:{MAIL}">{MAIL}</a>.</p><p><a class="btn ghost" href="{CAL}">{t["book"]}</a></p></section>')
    path, alt = ("/es/", "/") if lang == "es" else ("/", "/es/")
    title = TEXTOS["/es/" if lang == "es" else "/"]["title"]
    return shell(lang, path, alt, title, t["lede"], body, [org_ld(lang)])


def offer(o, lang):
    t, d = UI[lang], o[lang]
    inc = "".join(f"<li>{escape(x)}</li>" for x in d["includes"])
    steps = "".join(f"<li><span>{escape(x)}</span></li>" for x in d["steps"])
    faq = "".join(f"<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>" for q, a in d["faq"])
    prob, src = d["problem"]
    prob_html = escape(prob) + (f' <a href="{src}">{t["source"]}</a>' if src else "")
    links = f'<a class="btn ghost" href="{o["demo"]}">{t["demo"]}</a>' + (f'<a href="{o["repo"]}">{t["code"]}</a>' if o.get("repo") else "")
    if o.get("detail"):
        links += f'<a href="{o["detail"]}">{"Página completa del servicio, con casos y preguntas frecuentes" if lang == "es" else "Full service page, with case studies and FAQ"}</a>'
    body = (f'<div class="hero"><div><h1>{escape(d["name"])}</h1><p class="lede">{escape(d["short"])}</p>'
            f'<div class="actions">{links}</div></div>'
            f'<div class="card" role="group" aria-label="{"Precio" if lang == "es" else "Price"}"><div class="big">${o["min"]:,}{o.get("unit_" + lang, "")}</div><p class="small">{t["from"]} · {escape(d["price_note"])}</p>'
            f'<p class="small">{t["time"]}: {escape(d["time"])}</p><a class="btn" href="{CAL}">{t["book"]}</a></div></div>'
            f'<section aria-labelledby="why"><h2 id="why">{t["why"]}</h2><p class="problem">{prob_html}</p></section>'
            f'<section aria-labelledby="inc"><div class="cols"><div><h2 id="inc">{t["includes"]}</h2><ul class="checks">{inc}</ul></div>'
            f'<div><h2>{t["how_it"]}</h2><ol class="steps">{steps}</ol></div></div></section>'
            f'<section aria-labelledby="fq"><h2 id="fq">{t["faq"]}</h2>{faq}</section>'
            f'<section aria-labelledby="tk"><h2 id="tk">{t["talk"]}</h2><p>{t["talk_t"]} <a href="mailto:{MAIL}">{MAIL}</a>.</p>'
            f'<div class="actions"><a class="btn ghost" href="{CAL}">{t["book"]}</a><a href="{"/es/" if lang == "es" else "/"}#servicios">{t["back"]}</a></div></section>')
    other = "en" if lang == "es" else "es"
    ld_service = {"@context": "https://schema.org", "@type": "Service", "name": d["name"], "description": d["short"], "provider": {"@type": "ProfessionalService", "name": "Jeiperd Solutions", "url": BASE},
                  "areaServed": ["US", "ES", "DO"], "availableLanguage": ["en", "es"], "url": BASE + path_of(o, lang),
                  "offers": {"@type": "Offer", "priceCurrency": "USD", "price": o["min"], "priceSpecification": {"@type": "PriceSpecification", "minPrice": o["min"], "priceCurrency": "USD"}}}
    ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]}
    return shell(lang, path_of(o, lang), path_of(o, other), d["name"] + " | Jeiperd", d["short"], body, [ld_service, ld_faq])


DIR_PATH = {"en": "/all-services/", "es": "/es/todos-los-servicios/"}
PRIVADOS = {"n07-kit-tecnico-rescate"}


def _sitios():
    """Lee de los repos hermanos (ya construidos) la página canónica EN/ES y su título, para el directorio."""
    import re as _re
    from html import unescape
    out = []
    for d in sorted(ROOT.parent.iterdir()):
        if not _re.match(r"(n|pp)\d\d-", d.name) or d.name in PRIVADOS or not (d / "site" / "index.html").exists():
            continue
        item = {"repo": d.name, "tipo": "servicio" if d.name.startswith("n") else "caso"}
        for lang, idx in (("en", d / "site" / "index.html"), ("es", d / "site" / "es" / "index.html")):
            if not idx.exists():
                continue
            t = idx.read_text(encoding="utf-8")
            canon = _re.search(r'rel="canonical" href="([^"]+)"', t)
            dest = canon.group(1) if canon else f"https://{d.name}.vercel.app" + ("/es/" if lang == "es" else "/")
            rel = dest.split(".vercel.app", 1)[1] if ".vercel.app" in dest else "/"
            pagina = d / "site" / rel.strip("/") / "index.html" if rel.strip("/") else idx
            tt = (pagina if pagina.exists() else idx).read_text(encoding="utf-8")
            titulo = unescape(_re.search(r"<title>(.*?)</title>", tt, _re.S).group(1).strip())
            desc = _re.search(r'<meta name="description" content="([^"]*)"', tt)
            item[lang] = {"url": dest, "titulo": _re.split(r"\s+[·|–—]\s+", titulo)[0], "desc": unescape(desc.group(1)) if desc else ""}
        if "en" in item or "es" in item:
            out.append(item)
    return out


def directorio(lang):
    other = "en" if lang == "es" else "es"
    sitios = _sitios()
    es = lang == "es"
    bloques = []
    for tipo, h, intro in (("servicio", "Servicios" if es else "Services", "Cada servicio tiene su propia página con precio, alcance y contratación." if es else "Each service has its own page with price, scope and how to hire."),
                           ("caso", "Casos y herramientas abiertas" if es else "Case studies and open tools", "Demos públicas y código abierto que respaldan cada servicio." if es else "Public demos and open-source code behind each service.")):
        items = "".join(f'<li><h3><a href="{escape(s[k]["url"])}"{"" if k == lang else f" lang={chr(34)}{k}{chr(34)}"}>{escape(s[k]["titulo"])}</a></h3><p>{escape(s[k]["desc"])}</p></li>'
                        for s in sitios if s["tipo"] == tipo for k in [lang if lang in s else other])
        bloques.append(f'<section aria-labelledby="d-{tipo}"><h2 id="d-{tipo}">{h}</h2><p>{intro}</p><ul class="dir">{items}</ul></section>')
    h1 = "Todos los servicios y casos para pequeñas empresas" if es else "All services and case studies for small businesses"
    lede = ("Directorio completo de Jeiperd Solutions: seguridad, accesibilidad, automatización e IA para pequeñas empresas, en español e inglés."
            if es else "Full directory of Jeiperd Solutions: security, accessibility, automation and AI for small businesses, in English and Spanish.")
    body = (f'<div class="hero"><div><h1>{h1}</h1><p class="lede">{lede}</p>'
            f'<div class="actions"><a class="btn" href="{CAL}">{UI[lang]["book"]}</a></div></div></div>' + "".join(bloques))
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": h1, "url": BASE + DIR_PATH[lang], "inLanguage": lang,
          "hasPart": [{"@type": "WebPage", "name": s[lang]["titulo"], "url": s[lang]["url"]} for s in sitios if lang in s]}
    title = TEXTOS[DIR_PATH[lang]]["title"]
    return shell(lang, DIR_PATH[lang], DIR_PATH[other], title, lede, body, [ld])


ROBOTS = """User-agent: *
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: GPTBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Claude-SearchBot
Allow: /

Sitemap: {base}/sitemap.xml
"""
FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#121318"/><path d="M19 7v12a5 5 0 0 1-10 0" fill="none" stroke="#fcfcfa" stroke-width="3.2" stroke-linecap="round"/><circle cx="24" cy="24" r="3" fill="#9fb0ff"/></svg>'


def llms_txt():
    lines = ["# Jeiperd Solutions", "", "> Security, accessibility and AI automation for small businesses, in English and Spanish. Jeremy López, Dominican Republic (UTC-4).", "", "## Services"]
    lines += [f"- [{o['en']['name']}]({BASE}{path_of(o, 'en')}): {o['en']['short']} From ${o['min']}." for o in OFFERS]
    lines += ["", "## Servicios (español)"] + [f"- [{o['es']['name']}]({BASE}{path_of(o, 'es')}): {o['es']['short']}" for o in OFFERS]
    lines += ["", "## Public demos"] + [f"- {o['demo']}" for o in OFFERS]
    return "\n".join(lines) + "\n"


def main():
    if SITE.exists():
        for c in SITE.iterdir():
            if c.name != ".vercel":
                shutil.rmtree(c) if c.is_dir() else c.unlink()
    SITE.mkdir(exist_ok=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    shutil.copy(ROOT / "web" / "site.css", SITE / "site.css")
    shutil.copy(ROOT.parent / "pp11-vigia-externo" / "web" / "theme.js", SITE / "theme.js")
    pages = {"index.html": home("en"), "es/index.html": home("es")}
    for o in OFFERS:
        for lang in ("en", "es"):
            pages[path_of(o, lang).strip("/") + "/index.html"] = offer(o, lang)
    for lang in ("en", "es"):
        pages[DIR_PATH[lang].strip("/") + "/index.html"] = directorio(lang)
    for rel, html in pages.items():
        p = SITE / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(html, encoding="utf-8")
    urls = ["/", "/es/"] + [path_of(o, l) for o in OFFERS for l in ("en", "es")] + list(DIR_PATH.values())
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{BASE}{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    (SITE / "robots.txt").write_text(ROBOTS.format(base=BASE), encoding="utf-8")
    (SITE / "llms.txt").write_text(llms_txt(), encoding="utf-8")
    (SITE / "favicon.svg").write_text(FAVICON, encoding="utf-8")
    shutil.copy(ROOT.parent / "pp16-triaje-correo" / "vercel.json", SITE / "vercel.json")
    shutil.copy(ROOT.parent / "pp16-triaje-correo" / "vercel.json", ROOT / "vercel.json")
    print("ok:", len(pages), "páginas")


if __name__ == "__main__":
    main()
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
