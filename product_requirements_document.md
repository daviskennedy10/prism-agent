# Orange PRISM — Script & Storyboard Agent

**Version:** 0.1  
**Status:** Draft  
**Developer:** Dubem  
**Project Phase:** Stage 1 — Discovery Prototype  
**Estimated Development Effort:** 10–12 hours

## 1. Product Overview

Build a lightweight AI-powered prototype that takes structured brand information, generates multiple advertising script options, allows a human to select or edit a script, and converts the approved script into a detailed storyboard.

The prototype will support the initial Gardia commercial for Orange Group and demonstrate the proposed AI-assisted content creation workflow.

The system should be designed so its outputs can eventually integrate with the larger Orange PRISM video-generation platform.

## 2. Problem Statement

Creating advertising scripts and storyboards manually is time-consuming and requires repeatedly interpreting product information, brand guidelines, and marketing requirements.

The proposed solution uses an LLM to accelerate the creative planning process while keeping humans responsible for selecting, reviewing, and approving the generated content.

## 3. MVP Objectives

The prototype must:

1. Accept brand information in a structured format.
2. Generate three distinct advertising script options.
3. Allow a user to review, select, and optionally edit a script.
4. Generate a structured storyboard from the selected script.
5. Produce scene-by-scene descriptions suitable for downstream AI video generation.
6. Support adding Julian's brand-education Markdown file later without major architectural changes.
7. Allow users to export the selected script and storyboard.

## 4. User Workflow

**Step 1 — Brand Input**

The user provides relevant brand information, including:

- Product name and description
- Target audience
- Brand positioning
- Approved marketing claims
- Product benefits and sensory cues
- Product packaging and price
- Desired commercial duration

Initially, this information can be loaded from a local JSON or Markdown file.

**Step 2 — Script Generation**

The system sends the structured brand information and advertisement requirements to an LLM.

The model generates three distinct scripts, each including:

- Concept/title
- Creative approach
- Scene-level script content
- Dialogue or voiceover
- Approximate timing
- Product messaging

Scripts must follow Orange's required advertising structure and use only approved product claims.

**Step 3 — Human Selection**

The user reviews the generated scripts and selects one.

The user should also be able to edit the selected script before proceeding.

**Step 4 — Storyboard Generation**

The selected script is sent to the LLM for conversion into a detailed storyboard.

Each scene must include:

- Scene number
- Duration and timestamps
- Visual description
- Camera framing or movement
- Dialogue/voiceover
- On-screen text
- AI video-generation prompt

The total scene duration should match the requested commercial length.

**Step 5 — Export**

The user can export the finalized storyboard as structured JSON and optionally Markdown for human review.

## 5. Functional Requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | Load brand information from JSON | Must have |
| FR-02 | Load optional brand guidance from Markdown | Must have |
| FR-03 | Generate three script options | Must have |
| FR-04 | Support script selection | Must have |
| FR-05 | Allow editing selected script | Must have |
| FR-06 | Generate scene-by-scene storyboard | Must have |
| FR-07 | Produce structured JSON output | Must have |
| FR-08 | Flag potentially unapproved marketing claims | Must have |
| FR-09 | Export script and storyboard | Should have |
| FR-10 | Regenerate individual script options | Nice to have |

## 6. Proposed Technical Architecture

**Language:** Python  
**LLM Provider:** Anthropic Claude API  
**Interface:** Streamlit (minimal web UI)  
**Data Format:** JSON and Markdown  
**Persistence:** Local files for prototype

### Core Components

**Brand Loader**

Responsible for reading and validating brand information.

**Script Generator**

Builds the LLM request using brand information, approved claims, creative requirements, and the output schema.

**Storyboard Generator**

Converts the selected script into structured scene descriptions.

**Output Validator**

Checks the generated output for required fields, correct structure, scene timing, and possible violations of approved claims.

**User Interface**

Connects the components into a simple interactive workflow.

### Data Flow

Brand File → Brand Loader → Script Generator → Human Selection/Edit → Storyboard Generator → Output Validator → Export

## 7. Constraints and Non-Goals

The following are explicitly excluded from the initial prototype:

- Training or fine-tuning custom AI models
- Learning from existing YouTube commercials
- Multi-agent orchestration
- Actual AI video generation
- Higgsfield integration
- Automated social media publishing
- Analytics dashboards
- User authentication
- Database infrastructure
- Production deployment

The prototype should remain a single, straightforward LLM-powered workflow.

## 8. Development Milestones

### Milestone 1 — Project Setup

- Initialize Python project and virtual environment.
- Configure API credentials.
- Define project directory structure.
- Create a sample Gardia brand JSON file.
- Test basic communication with Claude.

**Deliverable:** Python application successfully communicates with the LLM.

### Milestone 2 — Brand Ingestion & Script Generation

- Implement brand information loading.
- Construct script-generation instructions.
- Request three distinct scripts.
- Parse and validate generated scripts.

**Deliverable:** Three structured commercial scripts generated from brand information.

### Milestone 3 — Script Selection & Storyboarding

- Implement script selection.
- Allow edits before storyboard generation.
- Implement storyboard-generation logic.
- Validate storyboard structure and timing.

**Deliverable:** Selected script produces a complete scene-by-scene storyboard.

### Milestone 4 — User Interface & Export

- Build a minimal Streamlit interface.
- Connect the generation workflow.
- Display scripts and storyboard.
- Implement JSON/Markdown export.

**Deliverable:** An end-to-end interactive prototype.

### Milestone 5 — Testing & Refinement

- Test with available Gardia brand information.
- Check consistency of generated outputs.
- Verify the model doesn't introduce unsupported product claims.
- Test missing or invalid input.
- Document known limitations.

**Deliverable:** Demonstrable prototype for Julian.

## 9. Acceptance Criteria

The prototype is considered complete when:

- [ ] Brand information can be loaded successfully.
- [ ] The system generates three different script options.
- [ ] Scripts follow the required advertisement structure.
- [ ] Unapproved claims are flagged for human review.
- [ ] The user can select and edit a script.
- [ ] A storyboard can be generated from that script.
- [ ] Each storyboard scene contains the required structured fields.
- [ ] Scene durations add up to the requested commercial length.
- [ ] Outputs can be exported and reviewed by Julian.
- [ ] The workflow works without Julian's additional Markdown training file.

**Important:** Automated claim checks support review but cannot guarantee advertising or NAFDAC compliance. Final approval remains with the human reviewer.

## 10. Future Extensibility

Although this prototype uses one LLM workflow, the system should maintain clear separation between brand ingestion, script generation, storyboard generation, and output validation.

These modules may later be extended into separate agents or integrated with the full Orange PRISM video-generation pipeline.

The priority is simplicity and correctness rather than premature abstraction.