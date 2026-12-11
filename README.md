# Brand VI Studio v2.0

A conversational skill for brand discovery, art-directed visual exploration, visual quality review, identity-system design, and rights-aware production asset delivery.

## What is new in v2.0
- A dedicated visual design engine for image generation, prompt construction, moodboards, Chinese wordmark design and composition.
- Separate creative-direction, visual-exploration, visual-review and finalization workflows.
- Evidence-based visual review rubric with hard-gate failures; scores do not replace human judgment.
- Practical QA for visual quality, logo legibility, cross-platform use and print production.
- Reusable visual design brief and review templates.

## Workflow
1. Discover brand strategy through short adaptive conversations.
2. Develop 2–3 distinct creative routes and annotated moodboards.
3. Generate concept imagery with structured prompts and controlled iteration.
4. Review candidates against brand fit, distinctiveness, composition, craft, application fitness and image integrity.
5. Reconstruct approved logo/type assets as editable vectors.
6. Build identity applications, validate rights and production conditions, and package deliverables.

## Lightweight quality improvement (Phase 1)
- A compact eight-case Golden Set for maintainers, not end users.
- An optional project profile to remember confirmed decisions and avoid repeating discovery questions.
- A quick internal smoke check for normal work; full regression only for shared workflow/rubric/tool changes or releases.
- Case-study and lesson-learned templates to promote validated cross-project knowledge without hard-coding one brand's preferences globally.
- No mandatory benchmark forms, long-running image generation, or heavy CI for ordinary projects.

## Repository map
- `SKILL.md`: primary agent instructions.
- `workflows/`: creative direction, exploration, review and finalization.
- `visual-design-engine/`: generation, prompt, moodboard, Chinese typography, composition and rubric.
- `quality-assurance/`: visual, logo, cross-platform and print checks.
- `references/`: interview, rights, color, Chinese wordmark, vector workflow and delivery guidance.
- `templates/`: brand brief, registers, visual design brief and review records.
- `scripts/`: basic structural, SVG and hash utilities.\n- `evaluation/`: compact Golden Set and lightweight regression procedure.\n- `CHANGELOG.md`: tracked design-system improvements.

## Install
Copy `SKILL.md`, `workflows/`, `visual-design-engine/`, `quality-assurance/`, `references/`, `templates/`, and `scripts/` into the skill directory used by your agent. Keep the directory name `brand-vi-studio`. Host-specific installation paths vary.

## Start
Invoke `brand-vi-studio`: "Help me build a complete visual identity system for [brand]. Start with a short discovery conversation."

## Quality and limitations
The rubric structures critique; it does not make aesthetics objective. Human review and user approval remain essential. Image generation is suitable for exploration and imagery, not a substitute for accurate Chinese typography, editable vectors or print production files. SVG is the default vector master; retain the native source format of the chosen design application. Adobe Illustrator and `.ai` are optional, not required.

No workflow can guarantee zero infringement, copyright protection or trademark registration. Commercial-use permission is distinct from copyright eligibility and trademark clearance. Native AI files, Pantone references and print-ready CMYK PDFs require appropriate software, verified references, printer specifications and validation.
