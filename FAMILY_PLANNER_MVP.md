# Family planner MVP

## Product contract
A Calgary-first natural-language planner for families. A request specifies date,
adult count, child ages in months, origin, maximum one-way drive, total CAD budget,
interests and optionally nap/meal windows. Default departure 10:00 and return
17:00 are editable assumptions. Resolve relative dates in America/Edmonton.

## Delivery stages
1. Same-origin responsive web prototype and structured intent API.
2. Enrich curated venue data with verified age participation/accompaniment,
   amenities, visit duration, price rules, source URLs and freshness.
3. Retrieve a graph neighborhood from PostgreSQL relationships and optional
   pgvector search; retrieve separately for activities, food and backup.
4. Obtain date-specific hourly forecast, road alerts and route matrix; select
   feasible stops with time windows, family admission, meals, taxes, fuel and
   parking. Verify primary and backup independently.
5. Generate a grounded narrative and packing checklist; show citations,
   uncertainty, editable constraints and a route map.

## Safety and quality gates
- Unknown data is not free, verified, open, safe or age-appropriate.
- Weekly opening hours do not prove event/session availability.
- No forecast beyond provider horizon; use seasonal context labeled as such.
- Do not persist provider content unless licensing permits it.
- Do not send postal code or exact home location to the language model.
- No public paid API rollout without authentication, quotas and abuse controls.
- Never label a plan feasible if a required cost or route is missing.
- If no feasible itinerary exists, return partial options with explicit gaps,
  or ask to relax constraints.
- Budget both primary and backup separately. Avoid recommending unsafe travel
  during warnings; offer a home-based alternative.
- Keep the existing recommendations endpoint backwards compatible.

## Acceptance benchmark
Cover mild winter, snowstorm, summer heat, rain, poor air quality, unknown
forecast, closure, no affordable option, mixed infant/toddler ages, exact
budget boundary, and missing routes. Measure groundedness, hard constraint
satisfaction, route and cost accuracy, freshness and latency.

This branch is a prototype, not a deployed or verified trip planner.
