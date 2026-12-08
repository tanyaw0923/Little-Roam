# Multilingual roadmap

Owner request: add English, French and additional languages reflecting Canada's population after the initial launch.

## Proposed rollout
1. English (en-CA).
2. French (fr-CA).
3. Punjabi (pa-Guru), Simplified Chinese (zh-Hans), Filipino/Tagalog (fil).
4. Spanish (es), Traditional Chinese (zh-Hant), Arabic (ar).
5. Hindi, Urdu, Vietnamese, Korean, Russian and other languages based on demand. Reassess using census and actual usage; consider Indigenous language partnerships rather than assuming machine translation is adequate.

This is a product priority, not a strict national population ranking. Calgary's leading non-official home languages differ from nationwide speaker counts. Written Chinese script preferences are not equivalent to spoken Mandarin or Cantonese.

Sources (2021 Census):
- https://www150.statcan.gc.ca/n1/daily-quotidien/250122/dq250122b-eng.htm
- https://www.calgary.ca/research/population-profile.html

## Implementation
Use translation dictionaries, locale-aware formatting, browser language as an initial suggestion, explicit user selection with persistence, and native-language labels in a globe selector beside the location control. Support RTL layout for Arabic/Urdu, appropriate font fallbacks, accessibility, and human review of translations especially safety guidance. Do not infer ethnicity or language from appearance.

Accept multilingual prompts and generate responses in selected language. Maintain one canonical venue graph and validated itinerary structure; translate descriptions, not factual values, official source URLs or addresses. Preserve CAD, km, Celsius, and America/Edmonton date semantics for Calgary. Evaluate cross-language constraint extraction and output consistency. No language should be marked available until its UI and planner response are tested.

Status: roadmap only; no translations or selector deployed. Do not block current homepage and itinerary development on this feature.
