param([Parameter(Mandatory=$true)][string]$Source,[int]$Minutes=120)
$ErrorActionPreference='Stop'
$end=[datetime]::UtcNow.AddMinutes($Minutes)
$file=Join-Path $PSScriptRoot 'turlar.jsonl'
$seen=@{}
if(Test-Path $file){foreach($line in Get-Content $file){$r=$line|ConvertFrom-Json;$seen[$r.id]=$r.veri|ConvertTo-Json -Compress -Depth 6}}
function Metric($value){if($value -is [int] -or $value -is [long] -or $value -is [double]){return $value}}
function Scores($obj){if($null -ne $obj){return [ordered]@{gecen=Metric $obj.gecen;kalan=Metric $obj.kalan;atlanan=Metric $obj.atlanan;sure_s=Metric $obj.sure_s}}}
do{
 if(!(Test-Path -LiteralPath $Source)){break}
 foreach($line in Get-Content -LiteralPath $Source -Encoding utf8){
  try{$a=$line|ConvertFrom-Json}catch{continue}
  if($a.tur -cnotmatch '^[AC][0-9]+[a-z]?$' -or $a.taraf -cnotin @('astra','claude')){continue}
  $item=[ordered]@{taraf=$a.taraf;commit=@([regex]::Matches([string]$a.commit,'\b[0-9a-f]{7,40}\b')|ForEach-Object {$_.Value});sure_s=Metric $a.sure_s;token_ham=Metric $a.token;test=Scores $a.test;kendi=Scores $a.test.kendi;tekrar=Scores $a.test.orkestra}
  $data=$item|ConvertTo-Json -Compress -Depth 6
  if($seen[$a.tur] -ne $data){
   [ordered]@{utc=[datetime]::UtcNow.ToString('o');id=$a.tur;veri=$item}|ConvertTo-Json -Compress -Depth 8|Add-Content -Path $file -Encoding utf8
   $seen[$a.tur]=$data
  }
 }
 if([datetime]::UtcNow -ge $end){break}
 Start-Sleep -Seconds 60
}while([datetime]::UtcNow -lt $end)
