#!/usr/bin/env python3
"""Apply Bar Pistolwhip'd branding and v1.0.3 metadata to pinned upstream BAR."""
from pathlib import Path
import re

ROOT = Path("upstream/BAR")
NEW_NAME = "Bar Pistolwhip'd"
# Android resources require an apostrophe escape in unquoted string text.
XML_NAME = NEW_NAME.replace("'", "\\'")
STRING_FILES = sorted((ROOT / "app/src/main/res").glob("values*/strings.xml"))
if not STRING_FILES:
    raise SystemExit("No Android string resource files found.")

for path in STRING_FILES:
    source = path.read_text(encoding="utf-8")
    source, app_count = re.subn(
        r'<string name="app_name">.*?</string>',
        f'<string name="app_name">{XML_NAME}</string>',
        source,
        count=1,
    )
    if app_count != 1:
        raise SystemExit(f"Expected exactly one app_name in {path}, found {app_count}")

    source, full_count = re.subn(
        r'<string name="app_name_full">.*?</string>',
        f'<string name="app_name_full">{XML_NAME}</string>',
        source,
        count=1,
    )
    if full_count != 1:
        raise SystemExit(f"Expected exactly one app_name_full in {path}, found {full_count}")

    # Update app-facing references while retaining the explicit upstream-origin
    # explanation, which must continue to identify original BAR/BCR attribution.
    lines = []
    for line in source.splitlines(keepends=True):
        if 'name="pref_project_origin_desc"' not in line:
            line = line.replace("BAR", XML_NAME)
            line = line.replace("Basic Audio Recorder", XML_NAME)
        lines.append(line)
    path.write_text("".join(lines), encoding="utf-8")

gradle_path = ROOT / "app/build.gradle.kts"
gradle = gradle_path.read_text(encoding="utf-8")
gradle, code_count = re.subn(r'(?m)^\s*versionCode\s*=\s*\d+\s*$',
                            "        versionCode = 4", gradle, count=1)
gradle, name_count = re.subn(r'(?m)^\s*versionName\s*=.*$',
                            '        versionName = "1.0.3"', gradle, count=1)
if code_count != 1 or name_count != 1:
    raise SystemExit("Could not safely update versionCode/versionName in app/build.gradle.kts")
gradle_path.write_text(gradle, encoding="utf-8")

print(f"Applied {NEW_NAME} to {len(STRING_FILES)} localized Android string files; version 1.0.3 (versionCode 4).")
