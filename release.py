"""Build self-contained desktop ZIPs and a single-file browser edition."""
import os, sys, subprocess, tempfile, shutil, zipfile, hashlib
from pathlib import Path
from prepare_model import prepare
prepare()

out=Path("dist")
out.mkdir(exist_ok=True)
prefix="Skillvoryn-0.1.0-"
docs=["LICENSE","README.md","NOTICES.md","REVIEW.md"]
def bundle(label,files):
    with zipfile.ZipFile(out/(prefix+label+".zip"),"w",zipfile.ZIP_DEFLATED,compresslevel=2) as z:
        for f in docs+sorted(Path("licenses").glob("*")):
            z.write(f,"Skillvoryn/"+str(f))
        for name,path in files.items():
            z.write(path,"Skillvoryn/"+name)
win=r'''@echo off
setlocal
cd /d "%~dp0"
set "DEST=%LOCALAPPDATA%\Skillvoryn-0.1.0"
if exist "%DEST%" (echo Already installed. Move the old folder first. & pause & exit /b 1)
mkdir "%DEST%" || exit /b 1
copy /y "Skillvoryn.exe" "%DEST%\" || exit /b 1
copy /y "*.md" "%DEST%\" 
copy /y "LICENSE" "%DEST%\"
xcopy "licenses" "%DEST%\licenses\" /E /I /Y
powershell.exe -NoProfile -Command "$s=New-Object -ComObject WScript.Shell; $l=$s.CreateShortcut([IO.Path]::Combine([Environment]::GetFolderPath('Programs'),'Skillvoryn.lnk')); $l.TargetPath=[IO.Path]::Combine($env:DEST,'Skillvoryn.exe'); $l.Save()"
start "" "%DEST%\Skillvoryn.exe"
'''
unix='''#!/bin/sh
set -eu
cd "$(dirname "$0")"
dest="$HOME/.local/share/skillvoryn-0.1.0"
if [ "$(uname)" = Darwin ]; then dest="$HOME/Applications/Skillvoryn 0.1.0"; fi
if [ -e "$dest" ]; then echo "Already installed at $dest"; exit 1; fi
mkdir -p "$dest"
cp -R Skillvoryn Start.command licenses LICENSE ./*.md "$dest/"
chmod +x "$dest/Skillvoryn" "$dest/Start.command"
echo "Installed to $dest"
if [ "$(uname)" = Linux ]; then
 mkdir -p "$HOME/.local/share/applications"
 printf '[Desktop Entry]\nType=Application\nName=Skillvoryn\nTerminal=true\nExec="%s/Skillvoryn"\n' "$dest" > "$HOME/.local/share/applications/skillvoryn-0.1.0.desktop"
fi
exec "$dest/Skillvoryn"
'''
with tempfile.TemporaryDirectory() as tmp:
    tmp=Path(tmp)
    def script(name,body):
        p=tmp/name
        p.write_bytes(body.encode())
        p.chmod(0o755)
        return p
    for system,title in [("windows","Windows"),("darwin","macOS"),("linux","Linux")]:
        for arch,chip in [("amd64","x64"),("arm64","ARM64")]:
            binary=tmp/(system+"-"+arch)
            if "--prebuilt" in sys.argv:
                shutil.copy2(Path("../bin")/binary.name,binary)
            else:
                subprocess.run(["go","build","-buildvcs=false","-trimpath","-ldflags=-s -w","-o",str(binary),"."],env=dict(os.environ,GOOS=system,GOARCH=arch,CGO_ENABLED="0"),check=True)
            binary.chmod(0o755)
            if system=="windows":
                files={"Skillvoryn.exe":binary,"Install.cmd":script("install.cmd",win.replace("\n","\r\n"))}
            else:
                files={"Skillvoryn":binary,"Install.command":script("install",unix),"Start.command":script("start",'#!/bin/sh\ncd "$(dirname "$0")"\nexec ./Skillvoryn\n')}
            bundle(title+"-"+chip,files)
    single=tmp/"Skillvoryn.html"
    subprocess.run([sys.executable,"portable.py",str(single)],check=True)
    bundle("Browser",{"Skillvoryn.html":single})
(out/"SHA256SUMS.txt").write_text("".join(hashlib.sha256(p.read_bytes()).hexdigest()+"  "+p.name+"\n" for p in sorted(out.glob(prefix+"*.zip"))))
