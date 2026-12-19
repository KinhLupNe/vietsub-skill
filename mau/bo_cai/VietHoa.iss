; Bộ cài .exe Việt hóa <Tên game> — Inno Setup 7 (lưu UTF-8 có BOM)
; Không tự chép file: đưa gói build\goi (bản release) vào {tmp} rồi gọi ĐÚNG bộ cài dự án (CaiDat.ps1, có manifest).
; Gỡ: gọi GoCaiDat.ps1 trong game (xóa theo manifest, trả game về gốc).
; Dựng: python tools\dung_goi.py --che-do release  →  ISCC.exe installer\VietHoa.iss

#define TenGame "<Tên game>"
#define PhienBan "1.0"
#define Credit "<credit>"

[Setup]
AppId={{<GUID mới cho mỗi game>}
AppName=Việt hóa {#TenGame}
AppVersion={#PhienBan}
AppPublisher=Việt hóa: {#Credit}
VersionInfoDescription=Việt hóa {#TenGame} — {#Credit}
DefaultDirName={autopf}\<Game>
DisableProgramGroupPage=yes
DirExistsWarning=no
AppendDefaultDirName=no
UsePreviousAppDir=yes
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
UninstallFilesDir={app}\_VietHoa_GoCai
UninstallDisplayName=Việt hóa {#TenGame} ({#Credit})
InfoBeforeFile=canh_bao_18.txt
OutputDir=..\build\phat_hanh
OutputBaseFilename=VietHoa_<TenGame>_KinhLup_v{#PhienBan}_Setup
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern

[Languages]
Name: "en"; MessagesFile: "compiler:Default.isl"

[Messages]
SelectDirLabel3=Chọn THƯ MỤC GAME (thư mục có file <Game>.exe), rồi bấm Next.
SelectDirBrowseLabel=Bấm Browse để chọn thư mục khác.
FinishedLabel=Đã cài xong bản Việt hóa. Mở game như bình thường. Gỡ cài: Control Panel hoặc GoCaiDat_VietHoa.bat trong thư mục game.

[Files]
Source: "..\build\goi\*"; DestDir: "{tmp}\goi"; Flags: recursesubdirs createallsubdirs ignoreversion deleteafterinstall
Source: "CaiDat.ps1"; DestDir: "{tmp}"; Flags: ignoreversion deleteafterinstall

[Run]
Filename: "powershell.exe"; Parameters: "-NoProfile -ExecutionPolicy Bypass -File ""{tmp}\CaiDat.ps1"" -Game ""{app}"" -Goi ""{tmp}\goi"""; StatusMsg: "Đang cài bản Việt hóa..."; Flags: runhidden waituntilterminated

[UninstallRun]
Filename: "powershell.exe"; Parameters: "-NoProfile -ExecutionPolicy Bypass -File ""{app}\_VietHoa\GoCaiDat.ps1"" -Game ""{app}"" -Yes"; Flags: runhidden waituntilterminated; RunOnceId: "GoVietHoa"

[Code]
function NextButtonClick(CurPageID: Integer): Boolean;
var Sz: Int64;
begin
  Result := True;
  if CurPageID = wpSelectDir then
  begin
    if not FileExists(AddBackslash(WizardDirValue) + '<Game>.exe') then
    begin
      MsgBox('Không thấy <Game>.exe trong thư mục này.' + #13#10 + 'Hãy chọn đúng thư mục game.', mbError, MB_OK);
      Result := False;
      exit;
    end;
    if FileSize64(AddBackslash(WizardDirValue) + '<Game>_Data\Managed\Assembly-CSharp.dll', Sz) and (Sz <> <kích thước Assembly-CSharp.dll>) then
      if MsgBox('Phiên bản game có vẻ khác bản đã thử (<phiên bản đã thử>, Assembly-CSharp <…> byte).' + #13#10 +
                'Bản Việt hóa có thể không hoạt động đúng. Vẫn cài?', mbConfirmation, MB_YESNO) = IDNO then
        Result := False;
  end;
end;
