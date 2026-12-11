# Vector workflow without Adobe Illustrator

## Default policy
SVG is the default editable vector master and interchange format. Do not require Adobe Illustrator or native `.ai` files to complete a brand identity project.

Retain:
1. A clean, editable SVG master for each logo/graphic.
2. The native project file of the application actually used, when that application has a distinct project format.
3. Exported PDF and PNG derivatives, with production status documented.

## Tool choices
- **Inkscape:** use SVG as both its native working document and interchange master. Keep a clean source SVG and export PDF/PNG; export EPS only when a receiving workflow needs it and validate it.
- **Affinity Designer:** retain the native Affinity project file (commonly `.afdesign`) plus SVG/PDF/PNG exports. Check the current application's export support and profile behavior.
- **CorelDRAW or other vector applications:** retain their actual native project format and export standards-compliant SVG/PDF. Treat AI compatibility as optional and verify with the recipient.

These are workflow options, not endorsements or guarantees that every feature round-trips identically.

## SVG master requirements
- Real paths/shapes for logo geometry; no embedded raster pretending to be vector.
- Correct viewBox, dimensions and aspect ratio.
- Avoid unnecessary editor metadata in the clean interchange copy.
- Keep live text only in the editable working copy when font licensing permits; create a separate outlined delivery copy where appropriate.
- Name layers/groups meaningfully where supported.
- Verify openability in at least one independent SVG renderer/editor.
- Compare the rendered SVG against the approved visual reference.

## PDF and print
PDF is a delivery format, not automatically a native editable project. For print, obtain printer specifications: trim, bleed, safe area, ICC profile/output condition, color intent, fonts, transparency and finishing. Preflight and request a proof where color or production fidelity matters.

## AI compatibility
Only produce `.ai` when the user or downstream supplier explicitly requires it. Never change another file's extension to `.ai`. If a compatible application can export AI, document the application/version and validate the result with Illustrator or the receiving party. Otherwise state that AI is not provided and supply SVG/PDF plus the actual native source.

## Acceptance
A project can be COMPLETE without `.ai` when:
- The SVG master is genuine editable vector.
- The native source file for the chosen application is included where applicable.
- PDF/PNG exports are validated for their intended use.
- The user has accepted the format set.
- Any vendor-specific requirements are met or explicitly outstanding.
