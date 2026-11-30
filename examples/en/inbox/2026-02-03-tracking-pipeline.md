---
date: 2026-02-03
topic: Tracking pipeline
processed: true
routed_to: [data/profile.md, data/timeline.md, data/skills.md, data/education.md, data/experiences/kestrel-freight.md, data/experiences/paperlane.md, data/projects/tracking-pipeline.md, data/projects/delay-alerts.md, data/projects/invoice-export.md, data/open-questions.md, memory/preferences.md]
---

# Tracking pipeline

- Robin joined Kestrel Freight as a backend engineer in April 2022, after working at Paperlane as a junior developer from September 2019 to March 2022.
- From January to September 2023 Robin worked on the real-time shipment tracking pipeline, on a team of five, using Python, Kafka and PostgreSQL.
- Before: carriers sent status updates in nightly batch files, so customers saw positions up to a day old and asked support.
- Robin designed the event schema and built the ingestion service that turns carrier updates into events; Robin made the consumer idempotent and ignore out-of-order events.
- The team chose Kafka over the existing Postgres queue table, for replay after bugs and several consumers; and chose to normalize carrier formats at ingestion.
- Results: median delay to customer-visible status dropped from about 18 hours to under 5 minutes (ops dashboard, first month). "Where is my shipment" tickets fell by about 30% in the next quarter (internal support report; private).
- Later projects: delivery delay alerts at Kestrel Freight (2024-02 to 2024-06, team of 3); invoice export service at Paperlane (2021-02 to 2021-08, team of 2).
- Studied computer science at Example State University, 2015 to 2019.
- Preference: keep the resume to one page; no buzzwords like "spearheaded".
