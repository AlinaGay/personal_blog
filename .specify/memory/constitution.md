<!--
  Sync Impact Report
  ==================
  Version change: 1.0.0 → 1.1.0
  Modified principles:
    - IV. Secure Admin Boundary: "HTTP Basic Authentication" →
      "session-based authentication with login form and secure cookie"
  Added sections: None
  Removed sections: None
  Templates requiring updates:
    - .specify/templates/plan-template.md ✅ no changes needed (generic)
    - .specify/templates/spec-template.md ✅ no changes needed (generic)
    - .specify/templates/tasks-template.md ✅ no changes needed (generic)
  Follow-up TODOs: None
-->

# Personal Blog Constitution

## Core Principles

### I. Server-Side Rendering Only

All pages MUST be rendered on the server using Jinja2 templates.
No client-side JavaScript is permitted. All user interactions
(navigation, form submissions, CRUD operations) MUST use standard
HTML forms and HTTP redirects. FastAPI serves fully rendered HTML
responses for every route.

**Rationale**: Keeps the stack simple, eliminates frontend build
tooling, and ensures the blog works without JavaScript enabled.

### II. Filesystem JSON Storage

All article data MUST be stored as individual JSON files on the
local filesystem. No database (SQL or NoSQL) is permitted. Each
article MUST be a self-contained JSON file with a unique identifier
derived from its filename. File I/O operations MUST handle
concurrent access safely.

**Rationale**: Eliminates database setup/migration complexity.
Articles are human-readable, version-controllable, and trivially
portable.

### III. Minimal Dependencies

The project MUST use only the following core dependencies:
Python, FastAPI, Jinja2, and uvicorn. Additional libraries MUST
be justified by a concrete need that cannot be met by the standard
library or existing dependencies. No ORMs, no frontend frameworks,
no build tools beyond pip.

**Rationale**: A personal blog does not warrant complex tooling.
Fewer dependencies mean fewer security surfaces and easier
maintenance.

### IV. Secure Admin Boundary

All admin routes (publish, edit, delete, dashboard) MUST be
protected by session-based authentication with a login form
and secure cookie. Guest routes (home page, article view) MUST
remain publicly accessible without authentication. Admin
credentials MUST NOT be hardcoded in source files; they MUST be
loaded from environment variables or a configuration file
excluded from version control.

**Rationale**: Clear separation between public and private
functionality. Session-based auth with a login form enables
proper logout support and a consistent user experience without
requiring client-side JavaScript.

### V. Clear Guest/Admin Separation

The application MUST enforce a strict boundary between guest-facing
and admin-facing functionality at the routing level. Guest routes
serve read-only content. Admin routes serve the dashboard and all
write operations (create, update, delete). Templates for guest and
admin sections MUST be organized in separate directories.

**Rationale**: Prevents accidental exposure of admin functionality
to unauthenticated users and keeps the codebase navigable.

## Technology Constraints

- **Language**: Python 3.11+
- **Framework**: FastAPI with Jinja2Templates for HTML rendering
- **Templating**: Jinja2 with template inheritance (base layout)
- **Styling**: Plain CSS — no preprocessors, no CSS frameworks
  required (optional lightweight framework permitted if justified)
- **Storage**: JSON files in a dedicated `data/articles/` directory
- **Server**: Uvicorn (development and production)
- **Auth**: Session-based authentication via login form and
  HttpOnly cookie
- **No JavaScript**: Zero client-side JS in delivered HTML
- **No REST API**: No JSON API endpoints; all routes return HTML

## Development Workflow

- All changes MUST be tested manually by verifying rendered pages
  in a browser before committing.
- Article JSON files MUST validate against a consistent schema
  (title, slug, content, author, created_at, updated_at).
- Templates MUST use Jinja2 inheritance with a shared base layout
  to avoid markup duplication.
- Commits MUST be atomic: one logical change per commit.
- The `data/articles/` directory MUST be excluded from version
  control (add to `.gitignore`) except for an optional seed/sample
  file for development.

## Governance

- This constitution is the authoritative guide for all development
  decisions on this project. When a proposed change conflicts with
  a principle, the principle takes precedence unless the
  constitution is formally amended first.
- **Amendment procedure**: Any principle change MUST be documented
  with rationale, the constitution version MUST be incremented per
  semantic versioning (MAJOR for removals/redefinitions, MINOR for
  additions, PATCH for clarifications), and the Last Amended date
  MUST be updated.
- **Compliance review**: Before merging any feature branch, verify
  that the change does not violate any stated principle. If a
  violation is necessary, amend the constitution first.

**Version**: 1.1.0 | **Ratified**: 2026-04-08 | **Last Amended**: 2026-04-08
