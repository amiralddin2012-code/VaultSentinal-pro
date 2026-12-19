# VaultSentinel – Project Analysis & Architecture

## Overview
VaultSentinel is a privacy-first multi-vault application.  
The app itself is a **secure container**. Inside it, users can create multiple independent encrypted vaults. Each vault has its own authentication method.

## Core Security Model

1. **Container Level**
   - One master authentication (Password / PIN / Pattern / Biometric)
   - Protects access to the list of vaults

2. **Vault Level**
   - Each vault has completely independent credentials
   - Files inside a vault are encrypted with a key derived from that vault’s credentials

3. **Encryption**
   - Algorithm: AES-256-GCM
   - Key Derivation: Argon2id
   - Keys are derived on-the-fly and never stored in plain text
   - Android Keystore is used for additional protection of sensitive material

4. **Zero-Knowledge Cloud**
   - When uploading a vault to Google Drive (or others), only the already-encrypted blobs are uploaded
   - The encryption keys stay exclusively on the user’s device

## Media Engines

| Type     | Package              | Purpose                          |
|----------|----------------------|----------------------------------|
| Video    | video_player + chewie| Secure in-app video playback     |
| Audio    | just_audio           | Music & voice notes playback     |
| Images   | photo_view           | Zoomable secure image viewer     |
| Files    | file_picker + open_filex | Import any file type          |
| Encryption | cryptography + pointycastle | AES-GCM + Argon2id        |

## Architecture
Clean Architecture is enforced:

- **Presentation** → UI + Riverpod providers
- **Domain** → Entities + Use Cases (pure Dart)
- **Data** → Repositories implementation, Hive, File system, Cloud APIs

This separation makes the encryption layer testable and replaceable.

## Current Status (v0.1.0)
- Project scaffold completed
- Encryption service foundation ready
- Basic theme + lock screen placeholder
- Domain entities defined
- Media type detection service ready

## Next Development Steps
1. Implement full authentication flow (Container + Vault)
2. Implement encrypted file storage on disk
3. Build Vaults List + Create Vault screens
4. Integrate real media players with decrypted streams
5. Add Google Drive encrypted backup
