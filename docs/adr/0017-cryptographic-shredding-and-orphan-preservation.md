# Cryptographic Shredding and Orphan-Preserving Deletion Architecture

Journaly employs a 30-day soft-delete Trash holding state to prevent accidental data loss from touch errors. Deleting an emotion check-in nullifies foreign key linkages without deleting associated journal entries, and emptying Trash executes a SQLCipher cryptographic VACUUM to zero out unallocated database pages and eliminate forensic plaintext remanence on physical storage.
