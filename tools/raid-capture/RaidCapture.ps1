# Raid capture: starts by itself when Raid opens, saves a picture of each new menu screen,
# and zips the pictures when Raid closes. It only looks. It never clicks, types, or touches the game.
# F9 = pause / resume.  F8 = take one picture now.  Closing this window ends it.
param([string]$OutDir = (Join-Path $PSScriptRoot 'captures'), [int]$MaxShots = 600, [int]$ZipEvery = 200)
$ErrorActionPreference = 'Stop'
$Title = 'Raid: Shadow Legends'

Add-Type -TypeDefinition @'
using System;
using System.Text;
using System.Runtime.InteropServices;
public static class RaidCap {
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L, T, R, B; }
  [StructLayout(LayoutKind.Sequential)] public struct POINT { public int X, Y; }
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll", CharSet = CharSet.Unicode)] static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] static extern bool GetClientRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] static extern bool ClientToScreen(IntPtr h, ref POINT p);
  [DllImport("user32.dll")] static extern short GetAsyncKeyState(int k);
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  public static string TitleOf(IntPtr h) { var s = new StringBuilder(256); GetWindowText(h, s, 256); return s.ToString(); }
  public static int[] Area(IntPtr h) {
    RECT r; var p = new POINT(); GetClientRect(h, out r); ClientToScreen(h, ref p);
    return new int[] { p.X, p.Y, r.R, r.B };
  }
  [DllImport("user32.dll", CharSet = CharSet.Unicode, EntryPoint = "FindWindowW")] static extern IntPtr FindWindow(IntPtr c, string t);
  public static bool IsOpen(string title) { return FindWindow(IntPtr.Zero, title) != IntPtr.Zero; }
  public static byte[] Gray(byte[] bgra) {
    var o = new byte[bgra.Length / 4];
    for (int i = 0; i < o.Length; i++) o[i] = (byte)((bgra[i*4+2] * 299 + bgra[i*4+1] * 587 + bgra[i*4] * 114) / 1000);
    return o;
  }
  // Raid's menus have a dark, even bar along the top. Most battles and the Bastion don't.
  public static bool HasMenuBar(byte[] t) {
    double m = 0, v = 0; int n = 56;
    for (int x = 4; x < 60; x++) m += t[x];
    m /= n;
    for (int x = 4; x < 60; x++) v += (t[x] - m) * (t[x] - m);
    return m <= 75 && Math.Sqrt(v / n) <= 26;
  }
  public static bool Pressed(int k) { return (GetAsyncKeyState(k) & 1) != 0; }
  // Share of cells whose brightness moved by more than 20 of 255.
  public static double Diff(byte[] a, byte[] b) {
    if (a == null || b == null) return 1.0;
    int n = 0; for (int i = 0; i < a.Length; i++) if (Math.Abs(a[i] - b[i]) > 20) n++;
    return (double)n / a.Length;
  }
}
'@

function Test-ShouldSave($Now, $Prev1, $Prev2, $Recent) {
  # A menu, still for about a second, unlike the last picture and not a repeat of a recent one.
  if (-not [RaidCap]::HasMenuBar($Now)) { return $false }
  if ([RaidCap]::Diff($Prev1, $Now) -gt 0.08 -or [RaidCap]::Diff($Prev2, $Now) -gt 0.08) { return $false }
  $n = 0
  foreach ($r in $Recent) {
    $n++
    $need = if ($n -eq $Recent.Count) { 0.08 } else { 0.04 }
    if ([RaidCap]::Diff($r.Thumb, $Now) -lt $need) { return $false }
  }
  return $true
}
if ($env:RAIDCAP_TEST) { return }

Add-Type -AssemblyName System.Drawing
[void][RaidCap]::SetProcessDPIAware()
$jpeg = [Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object { $_.MimeType -eq 'image/jpeg' }
$quality = New-Object Drawing.Imaging.EncoderParameters 1
$quality.Param[0] = New-Object Drawing.Imaging.EncoderParameter ([Drawing.Imaging.Encoder]::Quality), ([long]92)

function Get-Shot {
  $h = [RaidCap]::GetForegroundWindow()
  if ([RaidCap]::TitleOf($h) -ne $Title) { return $null }
  $a = [RaidCap]::Area($h)
  if ($a[2] -lt 400 -or $a[3] -lt 300) { return $null }
  $bmp = New-Object Drawing.Bitmap $a[2], $a[3]
  $g = [Drawing.Graphics]::FromImage($bmp)
  $g.CopyFromScreen($a[0], $a[1], 0, 0, $bmp.Size)
  $g.Dispose()
  return $bmp
}
function Get-Thumb($bmp) {
  $t = New-Object Drawing.Bitmap 64, 36
  $g = [Drawing.Graphics]::FromImage($t)
  $g.InterpolationMode = 'HighQualityBilinear'
  $g.DrawImage($bmp, 0, 0, 64, 36)
  $g.Dispose()
  $d = $t.LockBits((New-Object Drawing.Rectangle 0, 0, 64, 36), 'ReadOnly', 'Format32bppArgb')
  $raw = New-Object byte[] 9216
  [Runtime.InteropServices.Marshal]::Copy($d.Scan0, $raw, 0, 9216)
  $t.UnlockBits($d); $t.Dispose()
  return , [RaidCap]::Gray($raw)
}
function Save-Shot($bmp) {
  if (-not $script:dir) {
    $script:dir = Join-Path $OutDir ('raid-' + (Get-Date -Format 'yyyy-MM-dd-HHmmss'))
    [void](New-Item -ItemType Directory -Force $script:dir)
  }
  $script:count++; $script:total++
  $bmp.Save((Join-Path $script:dir ('{0:d3}.jpg' -f $script:count)), $jpeg, $quality)
  Write-Host "`r  $($script:total) pictures" -NoNewline
}
function Close-Folder($path) {
  # Zip one folder of pictures, and hand it to Google Drive for desktop when that is installed.
  $zip = "$path.zip"
  if (-not (Get-ChildItem $path -Filter *.jpg)) { return }
  Compress-Archive -Path (Join-Path $path '*.jpg') -DestinationPath "$path.part.zip" -Force
  Move-Item "$path.part.zip" $zip -Force
  Write-Host "`nReady: $zip"
  foreach ($d in [IO.DriveInfo]::GetDrives()) {
    $drive = Join-Path $d.Name 'My Drive\Raid Recording'
    if ($d.IsReady -and (Test-Path $drive)) { Copy-Item $zip $drive; Write-Host "Copied to $drive"; break }
  }
}
function Close-Batch {
  if ($script:dir) { Close-Folder $script:dir }
  $script:dir = $null; $script:count = 0
}

$first = $false
$lock = New-Object Threading.Mutex $true, 'RaidCaptureOnlyOne', ([ref]$first)
if (-not $first) { Write-Host 'Raid capture is already running.'; return }
$dir = $null; $count = 0; $total = 0; $paused = $false; $wasOpen = $false; $gone = 0
$recent = New-Object Collections.ArrayList
$prev1 = $null; $prev2 = $null
# Pictures left over from a run that was cut off (shutdown, crash).
if (Test-Path $OutDir) {
  Get-ChildItem $OutDir -Directory -Filter 'raid-*' | Where-Object { -not (Test-Path "$($_.FullName).zip") } |
    ForEach-Object { Close-Folder $_.FullName }
}
[void][RaidCap]::Pressed(0x78); [void][RaidCap]::Pressed(0x77)
Write-Host 'Raid capture is waiting for the game. Play as usual; you can minimise this window.'
Write-Host 'In the game: F9 pauses or resumes, F8 takes one picture (Fn+F9 / Fn+F8 on some laptops).'
while ($true) {
  if (-not [RaidCap]::IsOpen($Title)) {
    $gone++
    if ($wasOpen -and $gone -ge 3) { Close-Batch; $wasOpen = $false; $total = 0; $recent.Clear(); Write-Host 'Raid closed. Waiting for the next time.' }
    Start-Sleep -Seconds 3
    continue
  }
  $gone = 0
  if (-not $wasOpen) { $wasOpen = $true; Write-Host 'Raid is open. Capturing.' }
  if ([RaidCap]::Pressed(0x78)) {
    $paused = -not $paused
    if ($paused) { [Console]::Beep(500, 200); Write-Host "`nPaused." } else { [Console]::Beep(900, 200); Write-Host 'Capturing again.' }
  }
  $one = [RaidCap]::Pressed(0x77)
  if ($one -or (-not $paused -and $total -lt $MaxShots)) {
    $bmp = $null
    try { $bmp = Get-Shot } catch { }   # the screen is unreadable while locked or on a UAC prompt
    if ($bmp) {
      $now = Get-Thumb $bmp
      while ($recent.Count -and ((Get-Date) - $recent[0].At).TotalMinutes -gt 10) { $recent.RemoveAt(0) }
      if ($one -or (Test-ShouldSave $now $prev1 $prev2 $recent)) {
        Save-Shot $bmp
        [void]$recent.Add([pscustomobject]@{ Thumb = $now; At = Get-Date })
        if ($count -ge $ZipEvery) { Close-Batch }
      }
      $prev2 = $prev1; $prev1 = $now
      $bmp.Dispose()
    }
  }
  Start-Sleep -Milliseconds 450
}
