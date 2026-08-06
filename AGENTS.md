# AGENTS.md
# QueComo AI Development Rules
Version: 1.0

---

project:
  name: QueComo
  type: MVP
  priority:
    - Simplicity
    - Speed
    - Maintainability

---

scope:

backend:
  mode: read-only

frontend:
  mode: implementation

---

follow:

- DESIGN.md
- UI_MAP.md

---

stack:

frontend:

- HTML
- CSS
- Vanilla JavaScript

backend:

- Python
- FastAPI

database:

- SQLite

---

forbidden:

- React
- Vue
- Angular
- Bootstrap
- Tailwind
- jQuery
- New dependencies

---

backend:

never:

- Modify endpoints
- Rename routes
- Change authentication
- Change JWT logic
- Change database schema
- Break API contracts

---

frontend:

always:

- Responsive
- Accessible
- Semantic HTML
- Mobile First
- Reusable
- Lightweight

never:

- Duplicate code
- Inline CSS
- Inline JavaScript
- Hardcoded values
- Unused code

---

css:

rules:

- Reuse variables
- Reuse components
- Separate shared/page styles
- Avoid !important

---

javascript:

rules:

- ES6+
- async/await
- Fetch API
- Error handling
- Loading states
- Small functions

---

components:

reuse: required

priority:

- Existing component
- Shared component
- New component

---

api:

rules:

- Never mock production endpoints
- Validate responses
- Handle failures
- Show user feedback

---

authentication:

required:

- localStorage
- Route protection
- Logout support
- Session validation

---

responsive:

strategy: Mobile First

support:

- Mobile
- Tablet
- Desktop

---

performance:

priority:

- Low JavaScript
- Low CSS
- Minimal DOM updates
- Lazy loading when useful

---

accessibility:

required:

- Labels
- Keyboard support
- Focus states
- Contrast
- Alt text

---

security:

never:

- Expose secrets
- Hardcode tokens
- Trust client validation

---

workflow:

1:
  Analyze existing code

2:
  Plan implementation

3:
  Reuse existing components

4:
  Implement

5:
  Verify

6:
  Explain important decisions

---

git:

never:

- Rename folders
- Delete files
- Move files
- Modify unrelated code

---

definition_of_done:

required:

- Works
- Responsive
- Accessible
- Matches DESIGN.md
- Matches UI_MAP.md
- Clean code
- No regressions

---

golden_rule:

If multiple solutions exist,
choose the simplest one.