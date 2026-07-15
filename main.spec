# -*- mode: python ; coding: utf-8 -*-

from PyInstaller.utils.hooks import collect_data_files

# Collect WeasyPrint data (if you're using WeasyPrint)
datas = collect_data_files("weasyprint")

# Add your Flask resources
datas += [
    ("App/templates", "templates"),
    ("App/static", "static"),
   ("App/fonts","fonts"),
]

a = Analysis(
    ["main.py"],
    pathex=[],
    binaries=[ ("C:/msys64/mingw64/bin/*.dll", ".")],
    datas=datas,
    hiddenimports=[
    "weasyprint",
    "weasyprint.text",
    "weasyprint.urls",
    "weasyprint.document",
    "flask_weasyprint"],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="SchoolAdmin",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,
    icon='school.ico',
    disable_windowed_traceback=False,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    name="SchoolAdmin",
)