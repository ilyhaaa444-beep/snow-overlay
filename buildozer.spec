
[app]
title = Snow Overlay
package.name = snowoverlay
package.domain = org.snowproject

source.dir = .
source.include_exts = py,png,jpg,kv

version = 1.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.permissions = SYSTEM_ALERT_WINDOW, FOREGROUND_SERVICE
android.api = 35
android.minapi = 23

[buildozer]
log_level = 2
warn_on_root = 1
