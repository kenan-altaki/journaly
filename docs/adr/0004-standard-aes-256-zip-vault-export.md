---
status: deferred for Phase 1 (targeted for Phase 2; see ADR-0010)
---

# Standard AES-256 Encrypted ZIP for PC Vault Export

Journaly's export mechanism creates a password-protected, AES-256 encrypted standard ZIP archive containing the user's plain Markdown entries, image attachments, and SQLite database dump. This avoids requiring users to install custom desktop reader software or run local web servers, allowing immediate extraction and reading on any PC operating system using standard archive utilities like 7-Zip.
