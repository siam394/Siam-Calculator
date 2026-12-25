
[app]
title = Siam Calculator
package.name = siamcalculator
package.domain = org.siam
source.dir = .
source.include_exts = py,kv
version = 0.1

requirements = python3,kivy==2.3.2
orientation = portrait, landscape
fullscreen = 0

android.api = 36
android.minapi = 24
android.ndk = 29
android.archs = arm64-v8a
android.accept_sdk_license = True
android.skip_update = True
p4a.branch = develop

[buildozer]
log_level = 2
warn_on_root = 0
