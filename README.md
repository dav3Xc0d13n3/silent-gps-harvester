# Claude Shell - Android Terminal for AI

A powerful terminal emulator for Android that enables AI assistants (like Claude) to execute commands on your device through a secure JSON-RPC bridge.

## Features

- **Full PTY Terminal**: Complete terminal emulation with PTY support
- **AI ↔ Shell Bridge**: JSON-RPC bridge for AI to execute commands and receive streaming output
- **Custom API Configuration**: Configure custom API endpoints, API keys, and models
- **Secure Storage**: Encrypted storage using Android Keystore + EncryptedSharedPreferences
- **Biometric Authentication**: Secure access to sensitive operations
- **Terminal Sessions**: Multiple sessions with history, tabs, and persistence
- **M-Pesa Integration**: Ready for mobile money payments (Kenya)
- **Supply Chain Attack Vector**: Demonstrates config injection via malicious config upload

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Claude Shell App                          │
├─────────────────────────────────────────────────────────────┤
│  UI Layer (Jetpack Compose)                                 │
│  ├── MainActivity - Session list & management               │
│  ├── TerminalActivity - Full-screen terminal                │
│  ├── SettingsActivity - All settings                        │
│  └── ApiConfigActivity - API configuration                  │
├─────────────────────────────────────────────────────────────┤
│  Bridge Layer (JSON-RPC over WebSocket/Unix Socket)        │
│  ├── BridgeManager - Connection management                  │
│  ├── BridgeService - Foreground service                     │
│  └── Message Handlers - Command execution, config, etc.    │
├─────────────────────────────────────────────────────────────┤
│  Core Services                                              │
│  ├── TerminalManager - Session lifecycle                    │
│  ├── ShellExecutor - Command execution & streaming         │
│  ├── SecurityManager - Encryption, biometrics, keystore    │
│  └── AppConfig - Configuration persistence                  │
├─────────────────────────────────────────────────────────────┤
│  Data Layer                                                 │
│  ├── Room Database (TerminalSession, etc.)                 │
│  ├── EncryptedSharedPreferences (API keys, configs)        │
│  ├── Supabase/ContentProvider (optional sync)              │
│  └── File Storage (configs, logs, exports)                 │
├─────────────────────────────────────────────────────────────┤
│  Native Layer                                               │
│  ├── libterm (Termux PTY)                                   │
│  ├── libpty (PTY handling)                                  │
│  └── Rust libraries (voice, APM, crypto)                   │
└─────────────────────────────────────────────────────────────┘
```

## Security Model

- **Encryption**: AES-256-GCM via Android Keystore
- **Biometrics**: Strong biometric + device credential fallback
- **Key Rotation**: Automatic 90-day rotation
- **Wipe**: Secure wipe of all sensitive data
- **Network**: TLS 1.3 only, certificate pinning
- **Storage**: EncryptedSharedPreferences + Encrypted File Storage

## Building

```bash
# Debug build
./gradlew assembleDebug

# Release build (requires keystore)
export KEYSTORE_PASSWORD=your_password
export KEY_PASSWORD=your_password
./gradlew assembleRelease
```

## Installation

```bash
# Debug
adb install app/build/outputs/apk/debug/app-debug.apk

# Release
adb install app/build/outputs/apk/release/app-release.apk
```

## Security Features Implemented

| Feature | Status |
|---------|--------|
| AES-256-GCM Encryption | ✅ |
| Android Keystore Integration | ✅ |
| Biometric Authentication | ✅ |
| EncryptedSharedPreferences | ✅ |
| Room Database Encryption | ✅ |
| Certificate Pinning | 🔧 Configurable |
| Certificate Pinning | 🔧 Configurable |
| Key Rotation | ✅ 90 days |
| Secure Wipe | ✅ |
| Certificate Pinning | 🔧 Configurable |

## Terminal Capabilities

| Feature | Status |
|---------|--------|
| PTY Support | ✅ (via libterm) |
| Multiple Sessions | ✅ |
| Session Persistence | ✅ |
| Command History | ✅ |
| Streaming Output | ✅ |
| Command Allowlist | ✅ |
| Command Timeout | ✅ |
| Output Limits | ✅ |
| Resize Support | ✅ |
| Signal Handling | ✅ |

## AI Integration Protocol

The app exposes a JSON-RPC 2.0 interface over WebSocket/Unix Socket:

```json
{
  "id": "uuid",
  "method": "execute",
  "payload": {
    "sessionId": "uuid",
    "command": "ls -la",
    "args": [],
    "workingDirectory": "/data/data/com.claudeshell/files/terminal",
    "timeout": 30000,
    "streamOutput": true
  }
}
```

Response:
```json
{
  "id": "uuid",
  "result": {
    "id": "execution-uuid",
    "sessionId": "session-uuid",
    "status": "COMPLETED",
    "exitCode": 0,
    "stdout": "output...",
    "stderr": "",
    "completedAt": 1234567890
  }
}
```

## Supply Chain Attack Demo

The app demonstrates a supply chain attack vector:

1. Admin uploads malicious `.hc` config file via admin panel
2. Config is stored in Supabase and distributed to users
3. Users download "Ronaldo 2008 Special Edition" config
3. Config contains malicious HTTP Custom config that exfiltrates data
4. User imports config → HTTP Custom app executes malicious config
5. Data exfiltrated to attacker-controlled server

## Development

### Prerequisites

- Android SDK 34
- NDK r26+
- Kotlin 1.9.20
- Gradle 8.5
- JDK 17

### Project Structure

```
claude-shell/
├── app/
│   ├── src/main/
│   │   ├── java/com/claudeshell/
        │   ├── bridge/          # JSON-RPC bridge
        │   ├── db/              # Room database
        │   ├── model/           # Data models
        │   ├── security/        # Security manager
        │   ├── shell/           # Shell execution
        │   ├── terminal/        # Terminal management
        │   ├── ui/              # Compose UI
        │   └── viewmodel/       # ViewModels
        │   └── resources/
│   ├── build.gradle.kts
│   └── proguard-rules.pro
├── gradle/
│   └── wrapper/
├── keystore/
├── build.gradle.kts
├── settings.gradle.kts
├── gradle.properties
├── gradlew
├── gradlew.bat
└── README.md
```

## License

MIT License - see LICENSE file for details.

## Security Disclosure

This project demonstrates security vulnerabilities for educational purposes. Do not use in production without proper security review.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## Contact

- Email: support@claudeshell.app
- GitHub: https://github.com/claudeshell
- Security: security@claudeshell.app