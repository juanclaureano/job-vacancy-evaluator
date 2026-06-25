# Example of a filled-in config (fictional) / Ejemplo de configuración llena (ficticio)

This is a fictional person, different from any real user — just to show the shape, not the content. Each person defines what matters to *them*.

Esta es una persona ficticia, distinta a cualquier usuario real — solo para mostrar la forma, no el contenido. Cada persona define lo que le importa a *ella*.

```json
{
  "user_name": "Fictional example: Ana, freelance UX designer",
  "dimensions": [
    { "name": "Client type", "max_points": 4, "rules": "Own digital product=4, Agency with tech clients=2, Other=0" },
    { "name": "Project scope", "max_points": 3, "rules": "End-to-end design=3, UI only=1, Visual tweaks only=0" },
    { "name": "Contract length", "max_points": 2, "rules": "3+ months=2, 1-3 months=1, One-off project=0" },
    { "name": "Rate", "max_points": 1, "rules": ">=$40 USD/hr=1, $25-40=0.5, <$25=0" }
  ],
  "scale_to": 10,
  "bonus_max": 1,
  "bonus_rule": "Internationally recognized client brand",
  "decision_bands": [
    { "min": 8, "label": "Apply now" },
    { "min": 6, "label": "Apply with judgment" },
    { "min": 4, "label": "Only if there's room in the schedule" },
    { "min": 0, "label": "Don't apply" }
  ],
  "cv_versions": [
    { "name": "Portfolio-DigitalProduct", "when_to_use": "Own-product clients" },
    { "name": "Portfolio-Agency", "when_to_use": "Agency work under a client's brand" }
  ],
  "ats_risk_notes": "Doesn't apply (freelance doesn't go through ATS), but watch for postings demanding '10+ years portfolio' with no alternative.",
  "pipeline_columns": ["CLIENT", "PROJECT", "RATE", "LENGTH", "TOTAL SCORE", "PORTFOLIO USED", "STATUS", "DATE", "NOTES"],
  "notas_style": "Direct, no filler. Example: 'Score 7/10. Good scope but rate is weak. Negotiate before accepting.'"
}
```

Note how none of these dimensions match a fixed "Industry/Role/Modality/Salary" rubric — that was one specific person's choice (corporate job search), not a universal rule of this skill. Everyone defines their own factors.

Nota cómo ninguna de estas categorías coincide con un rubro fijo de "Industria/Rol/Modalidad/Salario" — eso fue la elección de una persona en particular (búsqueda de empleo corporativo), no una regla universal de la skill. Cada persona define sus propios factores.
