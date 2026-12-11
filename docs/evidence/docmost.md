# Docmost: duplicate-role review (not added)

- Candidate: `Docmost` (`docmost/docmost:latest`, PostgreSQL + Redis)
- Reviewed: 2026-12-11
- Issue: #27, "Apps pack: docs & whiteboards"
- Decision: **skip** - Docmost duplicates Outline's role as a modern real-time
  collaborative team wiki.

## What was compared

The catalog already contains two wiki/knowledge-base products:

- **Outline** (`outlinewiki/outline:latest`) - "Modern knowledge base and wiki
  for teams", with PostgreSQL and Redis. Outline supports real-time
  multiplayer document editing with live cursors, collections and nested
  documents, collection-level permissions, groups, comments and threads,
  public sharing, full-text search, and revision history. Its self-hosted
  stack is the same PostgreSQL + Redis shape proposed for Docmost.
- **BookStack** (`lscr.io/linuxserver/bookstack:latest`) - self-hosted wiki and
  documentation platform with local database-backed accounts. This already
  covers the "local-auth wiki" use case.

Docmost describes itself as an open-source Notion/Confluence alternative with
a real-time collaborative editor, Spaces, permissions, comments, page history,
public sharing, Markdown/HTML import-export, built-in Draw.io/Excalidraw/
Mermaid diagrams, Bases, and email/password or SSO authentication.

## Why it is a duplicate

Both Outline and Docmost occupy the same product role: a modern, team-oriented,
real-time collaborative wiki with spaces/collections, permissions, comments,
search, public sharing, and revision history. The deployment topology is also
the same (application + PostgreSQL + Redis). Docmost's extra built-in diagram
editors and Bases are useful features, but they do not create a distinct
catalog role:

- diagrams are covered by the **Excalidraw** template added in this batch;
- local-auth documentation is covered by **BookStack**;
- Outline already provides the real-time collaborative editor that issue #27
  says would be the only reason to add Docmost.

Adding Docmost now would put three wiki products in the catalog and create the
role overlap that CONTRIBUTING.md says requires a product decision. Issue #27
itself says: "Docmost is justified only if the product wants a real-time
collaborative editor; otherwise skip it to avoid role overlap." The product
already has that capability in Outline.

## Result

No Docmost template, metadata entry, setup note, or runtime test record was
added. No container, volume, network, or browser tab was created for Docmost,
so there is nothing to clean up.

Final cleanup check: no `docmost-test` container, volume, network, or browser
tab exists.

## Revisit criteria

If the product later decides it wants a Confluence-style wiki where local
email/password accounts and embedded diagrams are the priority, Docmost can be
reconsidered as a deliberate replacement/alternative to Outline (not as a
third parallel wiki). A future entry would use:

- image `docmost/docmost:latest`
- host port `18272:3000`
- `APP_URL=http://localhost:18272`
- `APP_SECRET=change-me`
- `DATABASE_URL=postgresql://docmost:docmost@db:5432/docmost?schema=public`
- `REDIS_URL=redis://redis:6379`
- volumes `docmost_data:/app/data` and a PostgreSQL data volume

That decision is out of scope for issue #27.
