# The reference tables in below, people and pocket were measured before the
# mountains and the house books. In a copied source tree this keeps both
# asleep, so the same tables come out again. The game's own source is never
# changed.
param([Parameter(Mandatory)][string]$Source)
function Edit-Sleep([string]$Name,[string]$Live,[string]$Still){
    $file=Join-Path $Source $Name
    $text=Get-Content -Raw -LiteralPath $file
    if($text.Split($Live).Count -ne 2){throw "Could not find the sleep line in $Name"}
    Set-Content -LiteralPath $file -Value $text.Replace($Live,$Still) -Encoding utf8NoBOM -NoNewline
}
Edit-Sleep 'dragons.txt' 'if dAsleep(g) {return 0}' 'if dAsleep(g) or 1 {return 0}'
Edit-Sleep 'houseways.txt' 'if dAsleep(g) {return 0}' 'if dAsleep(g) or 1 {return 0}'
Edit-Sleep 'ledger.txt' 'if g[12][14502] {return 0}' 'if g[12][14502] or 1 {return 0}'
