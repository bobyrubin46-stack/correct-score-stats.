[app]
title = Correct Score Stats
package.name = correctscorestats
package.domain = com.nathanngoy
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json,csv
version = 1.0.0
requirements = python3,kivy,pyjnius
orientation = portrait
fullscreen = 0
android.permissions = INTERNET,ACCESS_NETWORK_STATE
android.extra_manifest_application_arguments = src/android/extra_manifest_application_arguments.xml
android.api = 35
android.minapi = 24
android.skip_update = True
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.enable_androidx = True
p4a.bootstrap = sdl2

[buildozer]
log_level = 2
warn_on_root = 1
