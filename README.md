# Jeiperd Solutions · sitio de servicios

Sitio de venta de las 6 ofertas de la oleada 1 (español e inglés), cada una enlazada a su demo pública y su código:

| Oferta | Página | Demo |
|---|---|---|
| N1 DMARC a p=reject | /dmarc/ · /es/dmarc/ | https://pp02-dmarc-lab.vercel.app |
| N2 Accesibilidad WCAG 2.2 AA | /accessibility/ · /es/accesibilidad/ | https://pp01-wcag-auditor.vercel.app |
| N3 Técnico de marca blanca para MSPs | /msp-white-label/ · /es/msp-marca-blanca/ | https://pp11-vigia-externo.vercel.app |
| N9 Plan de cuidado web | /care-plan/ · /es/plan-de-cuidado/ | — |
| N18 Web blindada | /shielded-website/ · /es/web-blindada/ | https://pp20-web-blindada.vercel.app |
| N19 Triaje de correo + n8n | /email-automation/ · /es/automatizacion-de-correo/ | https://pp16-triaje-correo.vercel.app |

En vivo: https://jeiperd-servicios.vercel.app · español: https://jeiperd-servicios.vercel.app/es/

- Datos estructurados (ProfessionalService, Service, FAQPage), `robots.txt` abierto a buscadores y rastreadores de IA, `llms.txt` y sitemap.
- Pruebas: contraste de tokens, sin promesas prohibidas ("garantizado", "certificado"), un h1 por página y JSON-LD válido. axe: 0 violaciones en 14 páginas × claro/oscuro.
- Precios = precios de entrada del plan aprobado; cada proyecto se cotiza por escrito.

```
python scripts/build_site.py
python -m unittest discover -s tests -t .
```

Autor: Jeremy López · Licencia MIT
