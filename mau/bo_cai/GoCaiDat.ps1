# Bộ gỡ cài Việt hóa — đọc <game>\_VietHoa\manifest.tsv: xóa file đã thêm, trả file gốc đã ghi đè, xóa thư mục bộ cài tạo.
# Không đụng savedata của người chơi.
# Dùng: powershell -ExecutionPolicy Bypass -File GoCaiDat.ps1 [-Game <thư mục game>] [-Yes]
param([string]$Game, [switch]$Yes)
$ErrorActionPreference = 'Stop'
$EXE = '<Game>.exe'
if (-not $Game) { $Game = Split-Path -Parent $PSScriptRoot }   # mặc định: script nằm trong <game>\_VietHoa\
if (-not (Test-Path (Join-Path $Game $EXE))) { throw "Khong thay $EXE trong '$Game'." }
$Game = (Resolve-Path $Game).Path
$VHG = Join-Path $Game '_VietHoa'; $MAN = Join-Path $VHG 'manifest.tsv'; $BAK = Join-Path $VHG 'backup'
if (-not (Test-Path $MAN)) { throw "Khong thay manifest ($MAN) — ban Viet hoa chua duoc cai bang bo cai nay." }
if (Get-Process ($EXE -replace '\.exe$','') -ErrorAction SilentlyContinue) { throw "Game dang chay - tat game truoc khi go." }

$ds = foreach ($l in Get-Content -LiteralPath $MAN -Encoding UTF8) { if ($l -and -not $l.StartsWith('#')) { $p = $l.Split("`t"); [pscustomobject]@{ Loai = $p[0]; Duong = $p[1] } } }
$coBep = $ds | Where-Object { $_.Loai -eq 'thumuc' -and $_.Duong -eq 'BepInEx' }
if (-not $Yes) {
    Write-Host "Se go ban Viet hoa khoi: $Game"
    if ($coBep) { Write-Host "  Kem theo BepInEx (do bo cai nay cai) va moi thu trong thu muc BepInEx." }
    $tl = Read-Host "Go cai? (c/k)"; if ($tl -notmatch '^[cCyY]') { Write-Host "Da huy."; exit 1 }
}
$xoa = 0; $tra = 0
foreach ($e in $ds | Where-Object Loai -eq 'them') { $p = Join-Path $Game $e.Duong; if (Test-Path -LiteralPath $p) { Remove-Item -LiteralPath $p -Force; $xoa++ } }
foreach ($e in $ds | Where-Object Loai -eq 'thay') {
    $b = Join-Path $BAK $e.Duong
    if (Test-Path -LiteralPath $b) { Copy-Item -LiteralPath $b -Destination (Join-Path $Game $e.Duong) -Force; $tra++ }
    else { Write-Warning "Thieu ban goc trong backup: $($e.Duong)" }
}
# thư mục bộ cài tạo: xóa từ sâu ra ngoài (gồm file sinh lúc chạy: log, cache, config tự tạo)
foreach ($e in $ds | Where-Object Loai -eq 'thumuc' | Sort-Object { $_.Duong.Length } -Descending) {
    $p = Join-Path $Game $e.Duong; if (Test-Path -LiteralPath $p) { Remove-Item -LiteralPath $p -Recurse -Force }
}
Write-Host "Da go: xoa $xoa file, tra lai $tra file goc."
# tự xóa _VietHoa (chứa chính script này) sau khi thoát
Start-Process -WindowStyle Hidden cmd.exe -ArgumentList "/c timeout /t 2 >nul & rmdir /s /q `"$VHG`""
Write-Host "Game da ve ban goc."
