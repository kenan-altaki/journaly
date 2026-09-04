# Database Encryption at Rest via SQLCipher and Hardware Keyring

The local SQLite database will be encrypted at rest using SQLCipher. The database key is generated on-device, stored inside the platform secure hardware enclave (iOS Keychain / Android Keystore), and protected behind biometric authentication (FaceID / Fingerprint) and device fallback passcodes to guarantee data privacy even on compromised or shared devices.
