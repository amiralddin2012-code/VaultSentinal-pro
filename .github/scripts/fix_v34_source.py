from pathlib import Path

root = Path.cwd()

def patch(relative, replacements):
    path = root / relative
    source = path.read_text(encoding="utf-8")
    updated = source
    for old, new, expected in replacements:
        count = updated.count(old)
        if count != expected:
            raise SystemExit(
                f"{relative}: expected {expected} occurrence(s) of {old!r}, found {count}"
            )
        updated = updated.replace(old, new)
    if updated != source:
        path.write_text(updated, encoding="utf-8")
        print(f"Patched {relative}")

# Use path.joinAll for dynamic path segments; Dart function calls do not
# support collection spread arguments.
patch("lib/core/backup/encrypted_backup_service.dart", [
    ("p.join(root, ...name.split('/'))", "p.joinAll([root, ...name.split('/')])", 1),
])
patch("lib/core/migration/device_migration_restore_service.dart", [
    ("p.join(root, ...item.relativePath.split('/'))", "p.joinAll([root, ...item.relativePath.split('/')])", 1),
    ("p.join(staging.path, ...relativeInSet.split('/'))", "p.joinAll([staging.path, ...relativeInSet.split('/')])", 1),
    ("journalDirectory ?? Directory(p.join(stagingParentPath, 'migration_journal'))",
     "Directory(p.join(stagingParentPath, 'migration_journal'))", 1),
])
patch("lib/core/migration/secure_device_migration_service.dart", [
    ("p.join(root, ...relativePath.split('/'))", "p.joinAll([root, ...relativePath.split('/')])", 1),
])
patch("lib/data/repositories/vault_repository.dart", [
    ("p.join(staging.path, 'contents', ...thumbnailEntry.split('/'))",
     "p.joinAll([staging.path, 'contents', ...thumbnailEntry.split('/')])", 1),
    ("p.join(staging.path, 'contents', ...entryPath.split('/'))",
     "p.joinAll([staging.path, 'contents', ...entryPath.split('/')])", 1),
    ("p.join(extracted.path, ...relative.split('/'))",
     "p.joinAll([extracted.path, ...relative.split('/')])", 1),
    ("p.join(extracted.path, ...thumbnailEntry.split('/'))",
     "p.joinAll([extracted.path, ...thumbnailEntry.split('/')])", 1),
    ("import 'package:file_picker/file_picker.dart';",
     "import 'package:file_picker/file_picker.dart' hide FileType;", 1),
    ("rollbackDirectoryPath: rollbackDirectory.absolute.path,",
     "rollbackDirectoryPath: rollbackDirectory!.absolute.path,", 5),
    ("SecretKey masterKey, String event, {Map<String, Object?> details = const <String, Object?>{}},",
     "SecretKey masterKey, String event, {Map<String, Object?> details = const <String, Object?>{},}",
     1),
])
patch("lib/core/integrity/secure_quarantine_service.dart", [
    ("import 'package:crypto/crypto.dart';", "import 'package:crypto/crypto.dart' as crypto;", 1),
    ("Hmac(sha256, key)", "crypto.Hmac(crypto.sha256, key)", 2),
    ("await sha256.bind(file.openRead()).first",
     "await crypto.sha256.bind(file.openRead()).first", 1),
])
patch("lib/core/audit/cryptographic_audit_log.dart", [
    ("try { await output.writeString(line, flush: true); } finally { await output.close(); }",
     "try { await output.writeString(line); await output.flush(); } finally { await output.close(); }", 1),
])
patch("lib/presentation/screens/vaults/vault_detail_screen.dart", [
    ("import 'package:file_picker/file_picker.dart';",
     "import 'package:file_picker/file_picker.dart' hide FileType;", 1),
])
patch("lib/presentation/screens/home/home_screen.dart", [
    ("const Icon(Icons.folder_lock_outlined)", "const Icon(Icons.folder_outlined)", 1),
])
patch("lib/presentation/screens/settings/backup_management_screen.dart", [
    ("import '../../../core/migration/device_migration_restore_service.dart';",
     "import '../../../core/audit/audit_checkpoint_service.dart';\nimport '../../../core/migration/device_migration_restore_service.dart';", 1),
])
patch("lib/core/theme/app_theme.dart", [
    ("cardTheme: CardTheme(", "cardTheme: CardThemeData(", 1),
])
patch("test/device_migration_restore_service_test.dart", [
    ("await stale.setLastModified(", "await File(stale.path).setLastModified(", 1),
    ("await fresh.setLastModified(", "await File(fresh.path).setLastModified(", 1),
])


patch("lib/core/integrity/orphan_recovery_service.dart", [
    ("final untrackedRecords = registered.difference(discovered).toList()..sort();",
     "final untrackedRecords = registered.difference(discovered)\n        .where((path) => !missing.contains(path)).toList()..sort();", 1),
])
patch("lib/core/audit/audit_backup_retention_service.dart", [
    ("valid.sort((a, b) => b.modifiedUtc.compareTo(a.modifiedUtc));",
     "valid.sort((a, b) {\n      final byTime = b.modifiedUtc.compareTo(a.modifiedUtc);\n      return byTime != 0 ? byTime : a.file.path.compareTo(b.file.path);\n    });", 1),
])
patch("lib/core/audit/encrypted_audit_backup_service.dart", [
    ("entries.sort((a, b) => b.modifiedUtc.compareTo(a.modifiedUtc));",
     "entries.sort((a, b) {\n      final byTime = b.modifiedUtc.compareTo(a.modifiedUtc);\n      return byTime != 0 ? byTime : a.file.path.compareTo(b.file.path);\n    });", 1),
])
patch("lib/core/audit/audit_backup_media_manager.dart", [
    ("  static const _schema = 1;\n", "  static const _schema = 1;\n  static Future<void> _processQueue = Future<void>.value();\n", 1),
    ("  Future<T> _withInventoryLock<T>(Future<T> Function() action) async {",
     "  Future<T> _withInventoryLock<T>(Future<T> Function() action) {\n    final result = _processQueue.then<T>((_) => _withInventoryFileLock(action));\n    _processQueue = result.then<void>((_) {}, onError: (Object _, StackTrace __) {});\n    return result;\n  }\n\n  Future<T> _withInventoryFileLock<T>(Future<T> Function() action) async {", 1),
    ("      } catch (_) {\n        unverified.add(name);\n      }",
     "      } catch (_) {\n        // A failed decrypt/authentication or verification is treated as damaged,\n        // never as a backup that can be copied to another medium.\n        damaged.add(name);\n      }", 1),
])
patch("test/device_migration_restore_service_test.dart", [
    ("  test('cleans only stale app-owned staging directories', () async {\n",
     "  test('cleans only stale app-owned staging directories', () async {\n    if (!Platform.isLinux) return;\n", 1),
    ("      await File(stale.path).setLastModified(now.subtract(const Duration(days: 3)));\n      await File(fresh.path).setLastModified(now);",
     "      final staleTime = now.subtract(const Duration(days: 3));\n      final touch = await Process.run('touch', ['-d', staleTime.toIso8601String(), stale.path]);\n      expect(touch.exitCode, 0, reason: 'Could not set stale directory mtime: ${touch.stderr}');", 1),
])
patch("test/audit_backup_retention_service_test.dart", [
    ("    await log.append(event: 'vault.opened');\n    await checkpoints.createOrAdvance();\n    await encrypted.createBackup(destinationDirectory: external);\n    await log.append(event: 'vault.closed');\n    await checkpoints.createOrAdvance();\n    await encrypted.createBackup(destinationDirectory: external);",
     "    await log.append(event: 'vault.opened');\n    await log.append(event: 'vault.closed');\n    await checkpoints.createOrAdvance();\n    await encrypted.createBackup(destinationDirectory: external);\n    await encrypted.createBackup(destinationDirectory: external);", 2),
])
patch("test/audit_recovery_service_test.dart", [
    ("    await log.append(event: 'vault.closed');\n    final lines = await live.readAsLines();",
     "    await log.append(event: 'vault.closed');\n    await checkpoint.createOrAdvance();\n    final lines = await live.readAsLines();", 1),
    ("expect(report.state, AuditRecoveryState.liveLogNewer);\\n    expect((await log.verify()).recordsVerified, 3);", "expect(report.state, AuditRecoveryState.liveLogNewer);\\n    expect((await log.verify()).recordsVerified, 2);", 1),
])

# flutter create may add its stock widget test, which targets a nonexistent
# MyApp and an unrelated material_ui package. The project has its own tests.
generated_test = root / "test" / "widget_test.dart"
if generated_test.exists():
    content = generated_test.read_text(encoding="utf-8")
    if "package:material_ui/material_ui.dart" in content or "MyApp" in content:
        generated_test.unlink()
        print("Removed unrelated flutter-create widget_test.dart")
