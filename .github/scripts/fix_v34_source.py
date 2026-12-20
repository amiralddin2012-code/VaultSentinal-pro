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
     "import '../../../core/audit/audit_checkpoint_service.dart';\\nimport '../../../core/migration/device_migration_restore_service.dart';", 1),
])
patch("lib/core/theme/app_theme.dart", [
    ("cardTheme: CardTheme(", "cardTheme: CardThemeData(", 1),
])
patch("test/device_migration_restore_service_test.dart", [
    ("await stale.setLastModified(", "await File(stale.path).setLastModified(", 1),
    ("await fresh.setLastModified(", "await File(fresh.path).setLastModified(", 1),
])

# flutter create may add its stock widget test, which targets a nonexistent
# MyApp and an unrelated material_ui package. The project has its own tests.
generated_test = root / "test" / "widget_test.dart"
if generated_test.exists():
    content = generated_test.read_text(encoding="utf-8")
    if "package:material_ui/material_ui.dart" in content or "MyApp" in content:
        generated_test.unlink()
        print("Removed unrelated flutter-create widget_test.dart")
