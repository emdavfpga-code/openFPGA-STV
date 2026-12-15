# EmDav Sega ST-V v0.1.0. Builds the Pocket ZIP from this repository. Works with Windows PowerShell 5.1 and PowerShell 7.
[CmdletBinding()]param([string]$OutputDirectory=(Join-Path $PSScriptRoot 'dist'))
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.IO.Compression,System.IO.Compression.FileSystem
$version='0.1.0'
$out=Join-Path $OutputDirectory "EmDav-Sega-ST-V-v$version"
if(Test-Path $out){throw "Use a fresh output directory. $out already exists."}
New-Item $out -ItemType Directory -Force|Out-Null
foreach($folder in 'Assets','Cores','Platforms'){Copy-Item "$PSScriptRoot\$folder" $out -Recurse}
New-Item "$out\Assets\stv\common" -ItemType Directory -Force|Out-Null
foreach($file in 'games.json','CREDITS.md','LICENSE'){Copy-Item "$PSScriptRoot\$file" $out}
$utf8=New-Object Text.UTF8Encoding $false
$raw="https://raw.githubusercontent.com/emdavfpga-code/openFPGA-STV/v$version/"
$guide=[IO.File]::ReadAllText("$PSScriptRoot\README.md",$utf8)
$guide=$guide.Replace('](screenshots/',"](${raw}screenshots/").Replace('](Sega-ST-V.png)',"](${raw}Sega-ST-V.png)").Replace('](banner.svg)',"](${raw}banner.svg)")
[IO.File]::WriteAllText("$out\README.md",$guide,$utf8)
$extra=Get-ChildItem $out -Recurse -File|Where-Object{$_.Extension -in '.stv','.stvcfg','.rom','.sav','.zip' -or $_.Name -like 'stvbios*'}
if($extra){throw "Game files must not be packaged: $($extra.Name -join ', ')"}
$zip=[IO.Compression.ZipFile]::Open("$out.zip",'Create')
try{
    $root=(Get-Item $out).FullName.Length+1
    foreach($file in Get-ChildItem $out -Recurse -File|Sort-Object FullName){
        $name=$file.FullName.Substring($root).Replace('\','/')
        [void][IO.Compression.ZipFileExtensions]::CreateEntryFromFile($zip,$file.FullName,$name)
    }
    [void]$zip.CreateEntry('Assets/stv/common/')
}finally{$zip.Dispose()}
Get-FileHash "$out.zip"
