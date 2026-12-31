# Raid capture: saves a picture of the Raid window each time the screen changes and settles.
# It only looks. It never clicks, types, or touches the game. Nothing is installed or uploaded.
# F9 = start / stop a tour.  F8 = take one picture now.  Closing this window ends it.
param([string]$OutDir = (Join-Path $PSScriptRoot 'captures'), [int]$MaxShots = 400, [int]$IdleSeconds = 180)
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
  public static bool Pressed(int k) { return (GetAsyncKeyState(k) & 1) != 0; }
  // Share of cells whose brightness moved by more than 20 of 255.
  public static double Diff(byte[] a, byte[] b) {
    if (a == null || b == null) return 1.0;
    int n = 0; for (int i = 0; i < a.Length; i++) if (Math.Abs(a[i] - b[i]) > 20) n++;
    return (double)n / a.Length;
  }
}
'@

function Test-ShouldSave([double]$FromSaved, [double]$FromPrevious, [double]$Seconds) {
  # New screen compared with the last picture, not mid-animation, and at least a second later.
  return ($FromSaved -ge 0.08) -and ($FromPrevious -le 0.08) -and ($Seconds -ge 1.0)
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
  $o = New-Object byte[] 2304
  for ($y = 0; $y -lt 36; $y++) { for ($x = 0; $x -lt 64; $x++) {
    $c = $t.GetPixel($x, $y); $o[$y * 64 + $x] = [byte][int](($c.R * 299 + $c.G * 587 + $c.B * 114) / 1000) } }
  $t.Dispose()
  return , $o
}
function Save-Shot($bmp) {
  if (-not $script:dir) {
    $script:dir = Join-Path $OutDir ('raid-' + (Get-Date -Format 'yyyy-MM-dd-HHmmss'))
    [void](New-Item -ItemType Directory -Force $script:dir)
  }
  $script:count++
  $bmp.Save((Join-Path $script:dir ('{0:d3}.jpg' -f $script:count)), $jpeg, $quality)
  Write-Host "`r  $($script:count) pictures" -NoNewline
}
function Stop-Tour($why) {
  $script:on = $false
  Write-Host "`n$why"
  if ($script:dir) {
    Compress-Archive -Path (Join-Path $script:dir '*.jpg') -DestinationPath "$($script:dir).zip" -Force
    Write-Host "Ready: $($script:dir).zip"
    Start-Process explorer.exe "/select,`"$($script:dir).zip`""
  } else { Write-Host 'Nothing was captured.' }
  $script:dir = $null; $script:count = 0
  [Console]::Beep(500, 250)
}

$on = $false; $dir = $null; $count = 0
[void][RaidCap]::Pressed(0x78); [void][RaidCap]::Pressed(0x77)
Write-Host 'Raid capture is ready. In the game: F9 starts or stops a tour, F8 takes one picture.'
Write-Host 'On some laptops you need Fn+F9 and Fn+F8.'
while ($true) {
  if ([RaidCap]::Pressed(0x78)) {
    if ($on) { Stop-Tour 'Tour stopped.' }
    else {
      $on = $true; $dir = $null; $count = 0; $last = $null; $prev = $null
      $savedAt = Get-Date; $savedAt = $savedAt.AddSeconds(-5)
      [Console]::Beep(900, 150); Write-Host 'Capturing. Walk through your screens and pause a second on each.'
    }
  }
  $one = [RaidCap]::Pressed(0x77)
  if ($on -or $one) {
    $bmp = Get-Shot
    if ($bmp) {
      $now = Get-Thumb $bmp
      $age = ((Get-Date) - $savedAt).TotalSeconds
      if ($one -or (Test-ShouldSave ([RaidCap]::Diff($last, $now)) ([RaidCap]::Diff($prev, $now)) $age)) {
        Save-Shot $bmp; $last = $now; $savedAt = Get-Date
      }
      $prev = $now
      $bmp.Dispose()
    }
    if ($one -and -not $on) { Stop-Tour 'One picture taken.' }
  }
  if ($on -and $count -ge $MaxShots) { Stop-Tour "Stopped at $MaxShots pictures." }
  elseif ($on -and ((Get-Date) - $savedAt).TotalSeconds -gt $IdleSeconds) { Stop-Tour 'Stopped: nothing new for a while.' }
  Start-Sleep -Milliseconds 350
}
