# Final approved homepage — December 8, 2026

The owner explicitly selected the latest 1672 × 941 mockup as the source of truth for the front page. Supersedes all earlier homepage mockups and simplified SVG designs.

## Reference asset
Save the new original WebP as `design/homepage-final.webp`.
Expected dimensions: 1672 × 941; 356840 bytes.
SHA-256: bbe5760d23dd2a4ebe9fa3496d4a6db7783e9692669012110c17b49e032f7e3e
The existing homepage-reference.webp is the OLD version; do not mistake it for the final mockup. The final binary still needs uploading.

## Visual requirements
- Continuous detailed painterly Banff-inspired landscape: blue sky, snow-striped Rockies, turquoise lake, pines, rocks and wildflowers. No geometric mountain substitute or abrupt collage seam.
- Family with two adults, two small children and golden retriever in a plain red canoe, lower right; show their entire heads and canoe. No maple leaf on canoe. Inclusive fictional illustrations; diverse families across site.
- Light sky-blue top navigation with maple-leaf logo and Little Roam. wordmark; Explore, This Weekend, highlighted pale-yellow AI Trip Planner, Calgary AB location control.
- Exact headline: **Little adventurers. Big memories.** Bold brush-script typography, navy first line and red second line, yellow accent strokes and underline. No Canadian slogan ribbon.
- Large central rounded translucent white planner card, dark navy heading, yellow sparkle icon.
- Heading: Plan your family adventure.
- Prompt placeholder follows the approved Canmore day-trip example; do not claim full itineraries are implemented until validated.
- Five visible filters: Adults, Kids, Date, Max drive, Budget (CAD). Date must be dynamic, not hardcoded to screenshot.
- Expandable More options (child ages, postal code, interests); collect and validate exact child ages, reveal missing required fields on submission.
- Red pill-shaped Find family activities button until full itinerary generation is available.
- Keep current API functional, mobile-responsive layout, accessible HTML controls and reduced motion.

## Implementation
Separate clean scenic artwork (without baked-in text, controls or navigation) from real UI. Do not render this flattened screenshot as the actual website or substitute a simplified mountain graphic. Match composition and typography as closely as possible. Future language selector beside location, per MULTILINGUAL_ROADMAP.md.

This commit records the approved design only; it does not change the running frontend or deploy anything. Preserve main branch and existing API.
