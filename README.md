# VaultSentinel

**VaultSentinel** is a proprietary, high-security multi-vault application for Android (iOS planned for later).

It acts as a secure **container** that holds multiple independent encrypted vaults.  
Each vault has its own password / PIN / pattern. The main container also has its own protection.

## Key Features

- Multi-Vault system (Container + independent Vaults)
- Strong client-side encryption (AES-256-GCM + Argon2id)
- Encryption keys never leave the device (Zero-Knowledge)
- Support for **any file type** (video, audio, music, images, documents, archives...)
- Local encrypted storage + encrypted cloud backup (Google Drive, etc.)
- Biometric authentication (Fingerprint / Face)
- Intruder selfie, brute-force protection, decoy vault, panic mode
- Clean modern UI with Dark / Light theme + full Arabic RTL support
- Built-in secure media players (Video, Audio, Images)

## Security Highlights

- AES-256-GCM / ChaCha20-Poly1305
- Argon2id key derivation
- Android Keystore integration
- Secure file wiping
- Screenshot & screen recording blocking
- Hide from recent apps
- Automatic lock + shake/flip lock (optional)

## Tech Stack

- **Framework**: Flutter
- **Language**: Dart
- **State Management**: Riverpod / Bloc
- **Local Database**: Hive (encrypted) + secure file storage
- **Encryption**: pointycastle + cryptography + flutter_secure_storage
- **Media**:
  - Video: `media_kit` or `video_player` + `chewie`
  - Audio: `just_audio` + `audio_service`
  - Images: `photo_view` + `cached_network_image` (local)
- **Biometrics**: `local_auth`
- **Cloud**: `googleapis` (Google Drive) with client-side encryption before upload
- **Architecture**: Clean Architecture

## Project Structure

```text
lib/
├── core/                   # Encryption, theme, utils, constants
├── data/                   # Models, repositories, local & remote data sources
├── domain/                 # Entities, use cases, repository interfaces
├── presentation/           # Screens, widgets, providers
└── services/               # Background services, lock service, media services
```

## Getting Started

### Prerequisites
- Flutter stable SDK (the Android CI workflow validates the current dependency set)
- Android Studio / VS Code
- Android device or emulator running Android 9 (API 28) or later

### Installation

```bash
git clone https://github.com/YOUR_USERNAME/VaultSentinel.git
cd VaultSentinel
flutter pub get
flutter run
```

## Encryption Flow

1. User creates a vault and sets a password/PIN/pattern
2. Argon2id derives a strong key from the password + random salt
3. Every file added to the vault is encrypted with AES-256-GCM using that key
4. Encrypted files + metadata are stored locally
5. When uploading to cloud → the already encrypted vault is uploaded (keys stay on device)

## Roadmap

### Phase 1 – MVP (Current Focus)
- [x] Project structure
- [ ] Container lock screen
- [ ] Multi-vault creation & management
- [ ] Per-vault authentication
- [ ] File encryption & local storage
- [ ] Basic media viewers

### Phase 2 – Advanced Security
- [ ] Intruder selfie
- [ ] Decoy vault & Panic mode
- [ ] Screenshot blocking
- [ ] Secure delete

### Phase 3 – Cloud
- [ ] Google Drive encrypted backup
- [ ] Multi-vault selective upload/restore

### Phase 4 – Polish & iOS
- [ ] App icon changer
- [ ] Advanced gestures
- [ ] iOS version

## License

This project is proprietary software. All rights are reserved by the copyright holder. See the `LICENSE` file for the full English and Arabic terms. No redistribution, modification, or other use is permitted without prior written authorization.

## Disclaimer

VaultSentinel is designed for personal privacy.  
The developers are not responsible for any misuse or data loss.  
Always keep a secure backup of your recovery information.

---

**VaultSentinel** – Your files. Your keys. Your control.
