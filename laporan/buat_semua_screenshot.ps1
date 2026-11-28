$edge = "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
$htmlDir = "C:\Users\41123\Documents\KNIME_Workspace\laporan\html"
$shotDir = "C:\Users\41123\Documents\KNIME_Workspace\screenshots"

$files = Get-ChildItem -Path $htmlDir -Filter "*.html" | Sort-Object Name
foreach ($f in $files) {
    $out = Join-Path $shotDir ($f.BaseName + ".png")
    $url = "file:///" + ($f.FullName -replace '\\','/')
    Write-Host "Rendering: $($f.BaseName)"
    & $edge --headless --disable-gpu --hide-scrollbars --no-first-run --window-size=1280,900 "--screenshot=$out" $url 2>$null | Out-Null
    if (Test-Path $out) {
        $size = (Get-Item $out).Length
        Write-Host "  -> OK ($size bytes)"
    } else {
        Write-Host "  -> GAGAL"
    }
}
Write-Host "`nSelesai. Total PNG: $((Get-ChildItem $shotDir -Filter '*.png').Count)"
