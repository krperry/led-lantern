; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{6486187F-A400-4B0B-B204-588D14FA48C5}
AppName=LED Lantern
AppVersion={#AppVersion}
AppVerName=LED Lantern {#AppVersion}
DefaultDirName={autopf}\LED Lantern
DefaultGroupName=LED Lantern
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDLanternSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDLantern.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDLantern\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Lantern"; Filename: "{app}\LEDLantern.exe"
Name: "{autodesktop}\LED Lantern"; Filename: "{app}\LEDLantern.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDLantern.exe"; Description: "&Play LED Lantern now"; Flags: nowait postinstall skipifsilent
