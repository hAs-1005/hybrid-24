import os

manifest_path = os.path.join("android", "app", "src", "main", "AndroidManifest.xml")
with open(manifest_path, "r", encoding="utf-8") as f:
    content = f.read()

permissions = '''    <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
    <uses-permission android:name="android.permission.SCHEDULE_EXACT_ALARM" />
    <uses-permission android:name="android.permission.USE_EXACT_ALARM" />
    <uses-permission android:name="android.permission.WAKE_LOCK" />
    <uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED" />
    <uses-permission android:name="android.permission.VIBRATE" />'''

if "POST_NOTIFICATIONS" not in content:
    content = content.replace("<application", permissions + "\n    <application", 1)

with open(manifest_path, "w", encoding="utf-8") as f:
    f.write(content)

print("AndroidManifest.xml actualizado correctamente.")
