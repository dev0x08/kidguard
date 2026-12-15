#!/usr/bin/env bash
# Clean emulator only. No enrollment, privileged permissions, pairing, or real data.
set -euo pipefail
mkdir -p baseline-output
adb wait-for-device
for i in $(seq 1 30); do
  if adb shell getprop sys.boot_completed | tr -d '\r' | grep -qx 1; then break; fi
  sleep 2
done
adb shell svc wifi disable || true
adb shell svc data disable || true
adb shell input keyevent 82 || true
trap 'adb logcat -d -v threadtime > baseline-output/logcat.txt || true' EXIT
for spec in 'dev.kidguard:kidguard-debug.apk:child' 'dev.kidguard.parent:kidguard-parent-debug.apk:parent'; do
  IFS=: read -r pkg apk label <<< "$spec"
  adb install -r "apk-output/$apk"
  adb shell am start -W -n "$pkg/.MainActivity" | tee "baseline-output/$label-start.txt"
  sleep 5
  adb exec-out screencap -p > "baseline-output/$label.png"
  adb shell dumpsys activity activities > "baseline-output/$label-activities.txt"
  adb shell pidof "$pkg"
  grep -E 'mResumedActivity|topResumedActivity' "baseline-output/$label-activities.txt" | grep -F "$pkg/"
  echo "PASS: $label launched on API $(adb shell getprop ro.build.version.sdk)"
  adb shell am force-stop "$pkg"
done
