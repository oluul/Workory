---
type: project
name: Real-time shipment tracking pipeline
experience: kestrel-freight
role: Backend engineer
start: 2023-01
end: 2023-09
team_size: 5
tech: [Python, Kafka, PostgreSQL]
tags: [data pipelines, event streaming]
visibility: private
sources: [inbox/2026-02-03-tracking-pipeline.md]
updated: 2026-02-12
---

# Real-time shipment tracking pipeline

## Summary
<!-- One sentence: what the project is and what problem it solves. -->
Replaced nightly batch imports of carrier status updates with an event pipeline, so customers see shipment status within minutes.

## Background and problem
<!-- Why the project was needed. -->
Carriers sent status updates in nightly batch files. Customers saw shipment positions that were up to a day old, and "where is my shipment" questions went to support.

## Goals
<!-- What it set out to achieve. -->
Show carrier updates to customers within minutes instead of the next day.

## My role
<!-- What you were personally responsible for. -->
Designed the event schema and built the ingestion service that turns carrier updates into events.

> [!mentor] M-20260210-01 · question · pending · Sam
> Did you design the event schema on your own, or together with the platform team?
> Reason: "designed" and "co-designed with the platform team" read very differently on a resume.

## Approach
<!-- Overall approach, architecture, key flows. -->
Carriers either push updates by webhook or are polled. The ingestion service normalizes each update into one event schema and publishes it to Kafka; a consumer writes the latest status to the tracking database that the customer site reads.

## Key decisions
<!-- One subheading per decision. -->
### Decision: Kafka instead of a Postgres queue table {#d-kafka}
- Options: the existing Postgres queue table / Kafka
- Choice: Kafka
- Reason: events can be replayed after a bug, and several consumers can read the same stream.
- In hindsight: (missing)

### Decision: Normalize carrier formats at ingestion {#d-normalize-at-ingest}
- Options: each consumer parses carrier formats / the ingestion service converts everything to one schema
- Choice: convert at ingestion
- Reason: downstream services don't need to know which carrier an update came from.
- In hindsight: (missing)

## Challenges
<!-- The hardest problems and how they were solved. -->
Carriers resend updates and sometimes send them out of order. Robin made the consumer idempotent with a key of carrier, shipment and event time, and it ignores events older than the stored status.

## Results
<!-- One subheading per result; quantify where you can. -->
### Result: Tracking updates in minutes, not the next day {#r-latency}
Median delay from a carrier update to the status customers see dropped from about 18 hours to under 5 minutes (ops dashboard, first month after launch).

### Result: Fewer "where is my shipment" tickets {#r-tickets}
<!-- private: internal support figures and partner name -->
"Where is my shipment" tickets fell by about 30% in the quarter after launch (internal support report). The pilot carrier was Gullwing Parcel (fictional).
<!-- /private -->

## Reflection
<!-- What you learned. -->

## Open questions
<!-- Missing information. -->
- How many carriers are integrated.
- Whether the ticket figure can be used outside the company.
- In hindsight, was Kafka the right call?
