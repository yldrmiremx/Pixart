param([string]$Mailbox)
$ErrorActionPreference='Stop'
$log=Join-Path $PSScriptRoot 'izleme.log'
function Record-State([string]$message){Add-Content $log ("$(Get-Date -Format s) $message") -Encoding utf8}
$previous=''
$done=$false
$end=[datetime]::UtcNow.AddHours(12)
Record-State 'Yerel profiller için izleme başladı.'
while([datetime]::UtcNow -lt $end){
 try{
  $refs=@(git for-each-ref '--format=%(refname:short) %(objectname)' refs/heads/gelistirme/v0.2 refs/heads/gelistirme/v0.2-claude refs/heads/gelistirme/v0.2-astra)
  $state=$refs -join ','
  if($state -ne $previous){
   $map=@{}
   foreach($entry in $refs){$n,$h=$entry -split ' ';$map[$n]=$h}
   $base=$map['gelistirme/v0.2']
   $cli=$map['gelistirme/v0.2-astra']
   $viewer=$map['gelistirme/v0.2-claude']
   $merged=$false
   if($base -and (git ls-tree --name-only $base bin/pixart.cjs) -and (git show "${base}:viewer.js" | Select-String 'kimlik' -Quiet)){
    $merged=$true;$viewer=$base;$cli=$base
   }
   if($cli -and $viewer){
    $pair=$cli.Substring(0,8)+'-'+$viewer.Substring(0,8)
    $report=Join-Path $PSScriptRoot "$pair/KARSILASTIRMA.md"
    if(!(Test-Path $report)){
     $result=& node (Join-Path $PSScriptRoot 'tekrar.cjs') $cli $viewer 2>&1
     $code=$LASTEXITCODE
     if($code -eq 3){Record-State "$pair v2 bekleniyor"}
     elseif($code -eq 0 -and (Test-Path $report)){
      Record-State "$pair 98 örnek karşılaştırıldı"
      if($Mailbox -and (Test-Path -LiteralPath $Mailbox)){Copy-Item $report (Join-Path $Mailbox 'codex-98-sonuc.md') -Force}
      if($merged){$done=$true;break}
     }else{Record-State "$pair çalıştırma hatası $code";$result | Select-Object -First 4|Out-File (Join-Path $PSScriptRoot 'yerel-hata.log')}
    }
   }
   $previous=$state
  }
 }catch{Record-State 'Yerel işlem beklemede, bir sonraki kontrolde tekrar denenecek.'}
 Start-Sleep -Seconds 90
}
if($done){Record-State 'Bütünleşik sürüm ölçüldü.'}else{Record-State 'İzleme süresi doldu.'}
