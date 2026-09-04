---
status: amended by ADR-0016
---

# Database Encryption at Rest via SQLCipher and Hardware Keyring

The local SQLite database will be encrypted at rest using SQLCipher. The database key is generated on-device, protected primarily behind a mandatory user-defined Passcode for legal compulsion resistance (ADR-0016), with biometric authentication (FaceID / Fingerprint) and secure hardware enclave storage (iOS Keychain / Android Keystore) offered strictly as an opt-in secondary convenience layer.
