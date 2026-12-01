# START_ANLAGE - ein Menue fuer alles: Pi finden, Simulation, Echtbetrieb, Eingaenge ansehen, Tests,
# Code aufspielen, alles aus, Pi ausschalten. Wird von START_ANLAGE.exe / START_ANLAGE.bat gestartet.
# Laeuft OHNE Internet. Es werden KEINE Passwoerter gespeichert (Anmeldung am Pi per SSH-Schluessel).
# Anleitung: STARTEN_FUER_DUMMIES.md / doku\Sortieranlage_Starten_fuer_Dummies_Stand_2026-12-01.pdf
param([string]$PiAdresse = "")

$ErrorActionPreference = "Continue"
$OutputEncoding = New-Object Text.UTF8Encoding $false     # Befehle ohne unsichtbares BOM-Zeichen an den Pi schicken
$Ordner   = Split-Path -Parent $MyInvocation.MyCommand.Path
$Benutzer = "admin"
$Key      = Join-Path $HOME ".ssh\id_ed25519_hsnrpi"
$Merker   = Join-Path $Ordner "laptop\pi_adresse.txt"
$Pi       = $null
try { $Host.UI.RawUI.WindowTitle = "Sortieranlage - Start" } catch {}

function Gut($t)    { Write-Host "  [OK]  $t" -ForegroundColor Green }
function Schlecht($t, $tipp) { Write-Host "  [!!]  $t" -ForegroundColor Red; if ($tipp) { Write-Host "        -> $tipp" -ForegroundColor Yellow } }
function Info($t)   { Write-Host "        $t" -ForegroundColor Gray }
function Weiter     { Write-Host ""; Read-Host "  Weiter mit ENTER" | Out-Null }

function Port-Offen([string]$adresse, [int]$port = 22, [int]$ms = 1500) {
    try {
        $ip = [Net.IPAddress]::Parse($adresse)
        $c = New-Object Net.Sockets.TcpClient($ip.AddressFamily)
        $a = $c.BeginConnect($ip, $port, $null, $null)
        $ok = $a.AsyncWaitHandle.WaitOne($ms) -and $c.Connected
        $c.Close(); return $ok
    } catch { return $false }
}

function Ssh-Ziel([string]$adresse) { return "$Benutzer@$adresse" }

function Ist-Pi([string]$adresse) {
    $r = & ssh -o BatchMode=yes -o StrictHostKeyChecking=accept-new -o ConnectTimeout=6 -i $Key (Ssh-Ziel $adresse) "hostname" 2>$null
    return ($LASTEXITCODE -eq 0 -and "$r".Trim() -like "hsnrpi*")
}

function Pi-Finden {
    Write-Host ""; Write-Host "  Suche den Raspberry Pi ..." -ForegroundColor Cyan
    $kandidaten = New-Object System.Collections.Generic.List[string]
    if ($PiAdresse) { $kandidaten.Add($PiAdresse) }
    if (Test-Path $Merker) { $kandidaten.Add((Get-Content $Merker -TotalCount 1).Trim()) }
    foreach ($n in @("hsnrpi1", "hsnrpi1.local")) {
        try { foreach ($a in [Net.Dns]::GetHostAddresses($n)) { $kandidaten.Add($a.ToString()) } } catch {}
    }
    foreach ($k in ($kandidaten | Where-Object { $_ } | Select-Object -Unique)) {
        if ((Port-Offen $k) -and (Ist-Pi $k)) { return $k }
    }
    # Netz-Suche: alle Adressen im eigenen WLAN/LAN auf Port 22 pruefen (dauert ca. 10 s)
    Info "Name nicht gefunden - durchsuche das Netz ..."
    $eigene = Get-NetIPAddress -AddressFamily IPv4 -ErrorAction SilentlyContinue | Where-Object {
        $_.IPAddress -notlike "127.*" -and $_.IPAddress -notlike "169.254.*" -and $_.InterfaceAlias -notmatch "VMware|VirtualBox|vEthernet|Loopback" }
    foreach ($e in $eigene) {
        $netz = ($e.IPAddress -split "\.")[0..2] -join "."
        $versuche = @()
        foreach ($i in 1..254) {
            $c = New-Object Net.Sockets.TcpClient
            $versuche += [pscustomobject]@{ ip = "$netz.$i"; c = $c; a = $c.BeginConnect("$netz.$i", 22, $null, $null) }
        }
        Start-Sleep -Milliseconds 1500
        $offen = @($versuche | Where-Object { $_.c.Connected } | ForEach-Object { $_.ip })
        $versuche | ForEach-Object { try { $_.c.Close() } catch {} }
        foreach ($ip in $offen) { if ($ip -ne $e.IPAddress -and (Ist-Pi $ip)) { return $ip } }
    }
    return $null
}

function Pi-Pruefen {
    if (-not (Test-Path $Key)) {
        Schlecht "Auf diesem Laptop fehlt der Schluessel fuer den Pi." "Im Menue Punkt 9 (Ersteinrichtung) waehlen - einmalig, das Pi-Passwort tippt ein Mensch."
        return $false
    }
    if ($script:Pi -and (Port-Offen $script:Pi)) { return $true }
    $script:Pi = Pi-Finden
    if (-not $script:Pi) {
        Schlecht "Raspberry Pi nicht gefunden." "Laptop im WLAN 'TP-Link_25F4'? Pi eingeschaltet und 2 Minuten gewartet? Sonst Pi einmal aus- und einschalten."
        return $false
    }
    Set-Content -Path $Merker -Value $script:Pi -Encoding ascii
    Gut "Pi gefunden: $($script:Pi)"
    return $true
}

function Pi-Befehl([string]$befehl, [switch]$Interaktiv) {
    if ($Interaktiv) {
        # Live-Ausgabe direkt im Fenster; Strg+C geht an den Pi (Programm stoppt dort sauber, alles AUS).
        # Der Befehl darf keine doppelten Anfuehrungszeichen enthalten.
        $alt = [Console]::TreatControlCAsInput
        try {
            [Console]::TreatControlCAsInput = $true
            $argumente = "-t -o StrictHostKeyChecking=accept-new -o ConnectTimeout=8 -i `"$Key`" $(Ssh-Ziel $script:Pi) `"$befehl`""
            $p = Start-Process -FilePath "ssh" -ArgumentList $argumente -NoNewWindow -Wait -PassThru
            return $p.ExitCode
        } finally { [Console]::TreatControlCAsInput = $alt }
    }
    # Ohne Live-Bedienung: Befehle als Skript ueber die Eingabe schicken (keine Probleme mit Anfuehrungszeichen)
    $befehl | & ssh -o BatchMode=yes -o StrictHostKeyChecking=accept-new -o ConnectTimeout=8 -i $Key (Ssh-Ziel $script:Pi) "sed '1s/^\xEF\xBB\xBF//' | tr -d '\r' | bash -s" | Out-Host
    return $LASTEXITCODE
}

$ANDERE_STOPPEN = "pkill -f '[m]ain.py'; pkill -f '[i]o_monitor.py'; pkill -f '[a]usgaenge_aus.py'; sleep 1"
$ALLES_AUS_PY   = "python3 -c `"import config; config.HARDWARE_FREIGEGEBEN=True; from outputs import HatAusgaenge as H; a=H(); getattr(a,'ende',a.alle_aus)(); print('ALLES AUS: Band, Ventile, Kompressor')`""
$PRUEFUNG = @'
export PATH="$PATH:/usr/sbin:/sbin"
cd ~/sortieranlage || { echo "Programmordner ~/sortieranlage fehlt -> Menue 9 (Ersteinrichtung)"; exit 1; }
python3 -c "import config; p = config.anschluss_pruefen(); print('Programm vorhanden. Pin-Belegung:', 'OK' if not p else p)"
echo "Pi laeuft seit: $(uptime -p)"
vcgencmd get_throttled 2>/dev/null | grep -q '0x0$' && echo "Stromversorgung: OK" || echo "Stromversorgung: WARNUNG (Netzteil pruefen)"
i2cdetect -y 1 2>/dev/null | grep -q ' 48' && echo "Platine Automation HAT (0x48): erkannt" || echo "Platine Automation HAT (0x48): NICHT erkannt"
i2cdetect -y 1 2>/dev/null | grep -q ' 40' && echo "Platine Motor Driver (0x40): erkannt" || echo "Platine Motor Driver (0x40): NICHT erkannt"
systemctl is-active --quiet mosquitto && echo "MQTT-Postamt (Mosquitto): laeuft" || echo "MQTT-Postamt (Mosquitto): AUS"
'@

function Ja-Abfrage([string]$frage) {
    Write-Host ""; $a = Read-Host "  $frage  (zum Bestaetigen JA eintippen)"
    return ($a.Trim().ToUpper() -eq "JA")
}

function Sicherheits-Check {
    Write-Host ""
    Write-Host "  SICHERHEIT - bitte pruefen:" -ForegroundColor Yellow
    Write-Host "   - Niemand hat die Haende am Band, an den Zahnraedern oder an den Ventilen."
    Write-Host "   - Team Hardware bzw. eine verantwortliche Person steht an der Anlage."
    Write-Host "   - 9-V-Netzteil und Kompressor-Druckluft sind angeschlossen."
    Write-Host "   - STOPPEN jederzeit mit  Strg + C  (dann geht alles aus)."
    return (Ja-Abfrage "Alles geprueft?")
}

function Code-Abgleich {
    # Immer den NEUESTEN Stand starten: Programmdateien (*.py, *.sh) vom Laptop mit dem Pi vergleichen und
    # bei Unterschieden aufspielen. Laptop-Ordner = Hauptstand. Auf dem Pi eingestellte Ventil-Zeiten,
    # Zaehlerstand und Protokoll bleiben dabei unberuehrt.
    $quelle = Join-Path $Ordner "sortieranlage"
    $lokal = @{}
    Get-ChildItem $quelle -File | Where-Object { $_.Extension -in ".py", ".sh" } | ForEach-Object {
        $lokal[$_.Name] = (Get-FileHash $_.FullName -Algorithm SHA256).Hash.ToLower() }
    $pi = @{}
    $zeilen = "cd ~/sortieranlage 2>/dev/null && sha256sum *.py *.sh 2>/dev/null" |
        & ssh -o BatchMode=yes -o StrictHostKeyChecking=accept-new -o ConnectTimeout=8 -i $Key (Ssh-Ziel $script:Pi) "sed '1s/^\xEF\xBB\xBF//' | tr -d '\r' | bash -s"
    foreach ($z in $zeilen) { if ($z -match '^([0-9a-f]{64})\s+\*?(.+)$') { $pi[$Matches[2].Trim()] = $Matches[1] } }
    $anders = @($lokal.Keys | Where-Object { $pi[$_] -ne $lokal[$_] } | Sort-Object)
    if ($anders.Count -eq 0) { Gut "Programm auf dem Pi ist auf dem neuesten Stand."; return $true }
    Info "Neuer Stand auf dem Laptop ($($anders.Count) Datei(en): $(($anders | Select-Object -First 6) -join ', ')) - wird aufgespielt ..."
    return (Code-Aufspielen)
}

function Lauf([string]$titel, [string]$cmd) {
    if (-not (Code-Abgleich)) { Schlecht "Start abgebrochen - Programm konnte nicht aktualisiert werden."; return }
    Write-Host ""; Write-Host "  $titel - Stoppen mit Strg + C" -ForegroundColor Cyan; Write-Host ""
    Pi-Befehl "cd ~/sortieranlage && $ANDERE_STOPPEN; $cmd" -Interaktiv | Out-Null
    Write-Host ""; Write-Host "  Beendet." -ForegroundColor Cyan
}

function Code-Aufspielen {
    $quelle = Join-Path $Ordner "sortieranlage"
    $bat = Join-Path $env:TEMP "sortieranlage_aufspielen.bat"
    $ziel = (Ssh-Ziel $script:Pi).Replace("%", "%%")       # %-Zeichen (IPv6-Adresse) in .bat verdoppeln
    $ssh = "ssh -o BatchMode=yes -o StrictHostKeyChecking=accept-new -o ConnectTimeout=8 -i `"$Key`" $ziel"
    $zeile = "tar -cf - --exclude=__pycache__ --exclude=*.pyc --exclude=*.csv --exclude=*log*.txt --exclude=ventil_zeiten.txt --exclude=zaehler.json --exclude=*.tmp -C `"$quelle`" . | $ssh `"mkdir -p ~/sortieranlage && tar -xf - -C ~/sortieranlage && echo KOPIERT`""
    [IO.File]::WriteAllLines($bat, @("@echo off", $zeile), (New-Object Text.ASCIIEncoding))
    $r = & cmd /c $bat
    if ("$r" -match "KOPIERT") { Gut "Programm auf den Pi kopiert." } else { Schlecht "Kopieren fehlgeschlagen." "Verbindung pruefen, dann nochmal." ; return $false }
    Info "Pruefe das Programm auf dem Pi (Tests) ..."
    $code = Pi-Befehl "cd ~/sortieranlage && python3 selbsttest.py > /dev/null 2>&1 && python3 hardware_ersatztest.py > /dev/null 2>&1 && python3 zaehler_test.py > /dev/null 2>&1 && echo TESTS_OK"
    if ($code -eq 0) { Gut "Alle Tests bestanden." } else { Schlecht "Ein Test ist durchgefallen." "Menue Punkt 5 zeigt die Einzelheiten." }
    return $true
}

# ------------------------------------------------------------------------------------------ Menue
while ($true) {
    Clear-Host
    Write-Host ""
    Write-Host "  ==========================================================" -ForegroundColor White
    Write-Host "     SORTIERANLAGE  -  Team Software HSNR  -  Startmenue" -ForegroundColor White
    Write-Host "  ==========================================================" -ForegroundColor White
    if ($script:Pi) { Write-Host "     Pi: $($script:Pi)" -ForegroundColor Green } else { Write-Host "     Pi: noch nicht verbunden" -ForegroundColor DarkGray }
    Write-Host ""
    Write-Host "   1  Verbindung zum Pi pruefen"
    Write-Host "   2  Simulation starten            (nichts bewegt sich - Testdaten fuers Peakboard)"
    Write-Host "   3  SORTIEREN (Testbetrieb)       (so hat es am 01.12. funktioniert - EMPFOHLEN)" -ForegroundColor Yellow
    Write-Host "   4  Normalbetrieb mit Impulstaster (erst wenn der Impulstaster repariert ist)" -ForegroundColor Yellow
    Write-Host "   5  Tests ausfuehren              (Selbst-, Ersatz- + Zaehlertest, bewegt nichts)"
    Write-Host "   6  Eingaenge live ansehen        (Lichtschranken, Taster, Farbsensor - bewegt nichts)"
    Write-Host "   7  Werte live ansehen            (was das Peakboard bekommt)"
    Write-Host "   8  Programm vom Laptop auf den Pi kopieren (nach Aenderungen)"
    Write-Host "   9  Ersteinrichtung des Pi        (einmalig / neuer Laptop - startet PI_EINRICHTEN)"
    Write-Host "  10  ALLES AUS                     (Band, Ventile, Kompressor sofort aus)" -ForegroundColor Red
    Write-Host "  11  Pi ausschalten                (vorher 9 V ausschalten!)"
    Write-Host "  12  Ventil-Zeiten aendern         (Klotz landet vor/hinter der Rutsche)"
    Write-Host "  13  Zaehler auf 0 setzen (RESET)  (Peakboard zaehlt sonst nach Neustart weiter)"
    Write-Host "  14  Sortierprotokoll ansehen      (jeder Klotz + jede Stoerung, Kopie auf den Laptop)"
    Write-Host "   0  Beenden"
    Write-Host ""
    $w = (Read-Host "  Nummer eingeben und ENTER").Trim()
    switch ($w) {
        "0"  { exit 0 }
        "1"  { $script:Pi = $null; if (Pi-Pruefen) { Pi-Befehl $PRUEFUNG | Out-Null }; Weiter }
        "2"  { if (Pi-Pruefen) { Lauf "SIMULATION" "python3 main.py --dauer --echtzeit" }; Weiter }
        "3"  { if ((Pi-Pruefen) -and (Sicherheits-Check)) {
                   Info "Band laeuft dauernd, Ventil nach Zeit (ventil_zeiten.txt), Fehler gehen nach 5 s selbst weg."
                   Lauf "SORTIEREN (TESTBETRIEB)" "bash start_testbetrieb.sh" }; Weiter }
        "4"  { if ((Pi-Pruefen) -and (Sicherheits-Check)) { Lauf "NORMALBETRIEB MIT IMPULSTASTER" "SORTIER_HARDWARE_FREIGEGEBEN=ja python3 main.py --modus hardware" }; Weiter }
        "13" {
                 if ((Pi-Pruefen) -and (Ja-Abfrage "Alle Zaehler (sortiert gesamt, je Farbe, Stoerungen) wirklich auf 0 setzen?")) {
                     Pi-Befehl "cd ~/sortieranlage && python3 main.py --zaehler-reset 2>&1 | tail -2" | Out-Null
                     Gut "Zaehler auf 0 gesetzt - auch im laufenden Programm und auf dem Peakboard."
                 }
                 Weiter }
        "14" {
                 if (Pi-Pruefen) {
                     Write-Host ""; Write-Host "  Letzte Eintraege im Sortierprotokoll:" -ForegroundColor Cyan
                     Pi-Befehl "cd ~/sortieranlage && if [ -f sortierlog.csv ]; then head -1 sortierlog.csv; tail -15 sortierlog.csv | grep -v '^zeit;'; echo; echo `$(grep -c ';sortiert;' sortierlog.csv) Kloetze sortiert, `$(grep -c ';fehler;' sortierlog.csv) Stoerungen im Protokoll; else echo 'Noch kein Protokoll (entsteht beim ersten Echtbetrieb).'; fi" | Out-Null
                     $ziel = Join-Path $Ordner ("pi_berichte\sortierlog_" + (Get-Date -Format "yyyy-MM-dd_HHmm") + ".csv")
                     $inhalt = & ssh -o BatchMode=yes -o ConnectTimeout=8 -i $Key (Ssh-Ziel $script:Pi) "cat ~/sortieranlage/sortierlog.csv 2>/dev/null"
                     if ($inhalt) { [IO.File]::WriteAllLines($ziel, [string[]]$inhalt, (New-Object Text.UTF8Encoding $true)); Gut "Kopie auf dem Laptop: $ziel (mit Excel oeffnen)" }
                 }
                 Weiter }
        "12" {
                 if (Pi-Pruefen) {
                     Write-Host ""; Write-Host "  Aktuelle Zeiten (Sekunden von der 2. Lichtschranke bis zum Ventil):" -ForegroundColor Cyan
                     Pi-Befehl "grep -E '^(weiss|rot|blau)=' ~/sortieranlage/ventil_zeiten.txt" | Out-Null
                     Info "Ventil stoesst ZU FRUEH (Klotz noch nicht da) -> Zeit GROESSER. Klotz ist schon VORBEI -> Zeit KLEINER."
                     Info "Am besten in Schritten von 0,2 s aendern."
                     Info "Nur ENTER = Wert bleibt. Wirkt sofort beim naechsten Klotz (kein Neustart noetig)."
                     $neu = @{}
                     foreach ($f in "weiss", "rot", "blau") {
                         $e = (Read-Host "  Neue Zeit fuer $f (z. B. 3.9)").Trim().Replace(",", ".")
                         if ($e) {
                             $z = 0.0
                             if ([double]::TryParse($e, [Globalization.NumberStyles]::Float, [Globalization.CultureInfo]::InvariantCulture, [ref]$z) -and $z -gt 0 -and $z -lt 30) { $neu[$f] = $z.ToString([Globalization.CultureInfo]::InvariantCulture) }
                             else { Schlecht "'$e' ist keine gueltige Zeit (0..30 s) - $f bleibt unveraendert." }
                         }
                     }
                     if ($neu.Count) {
                         $sed = ($neu.GetEnumerator() | ForEach-Object { "-e 's/^$($_.Key)=.*/$($_.Key)=$($_.Value)/'" }) -join " "
                         Pi-Befehl "sed -i $sed ~/sortieranlage/ventil_zeiten.txt && grep -E '^(weiss|rot|blau)=' ~/sortieranlage/ventil_zeiten.txt" | Out-Null
                         Gut "Gespeichert."
                     }
                 }
                 Weiter }
        "5"  { if (Pi-Pruefen) { Pi-Befehl "cd ~/sortieranlage && python3 selbsttest.py 2>/dev/null | tail -7; python3 hardware_ersatztest.py 2>/dev/null | tail -1; python3 zaehler_test.py 2>/dev/null | tail -1" | Out-Null }; Weiter }
        "6"  { if (Pi-Pruefen) { Lauf "EINGAENGE LIVE (nur lesen)" "python3 io_monitor.py" }; Weiter }
        "7"  { if (Pi-Pruefen) { Write-Host ""; Write-Host "  WERTE FUERS PEAKBOARD - Stoppen mit Strg + C" -ForegroundColor Cyan
                                  Pi-Befehl "mosquitto_sub -h localhost -u `$(sed -n 1p ~/.sortieranlage_mqtt) -P `$(sed -n 2p ~/.sortieranlage_mqtt) -t 'sortieranlage/wert/#' -v" -Interaktiv | Out-Null }; Weiter }
        "8"  { if (Pi-Pruefen) { Code-Aufspielen }; Weiter }
        "9"  {
                 $bat = Join-Path $Ordner "PI_EINRICHTEN.bat"
                 if (Test-Path $bat) { Info "PI_EINRICHTEN startet in einem eigenen Fenster (Pi-Passwort tippt ein Mensch)."; Start-Process -FilePath $bat -WorkingDirectory $Ordner -Wait }
                 else { Schlecht "PI_EINRICHTEN.bat fehlt im Ordner." "Ganzen Ordner von GitHub laden." }
                 Weiter }
        "10" { if (Pi-Pruefen) { Pi-Befehl "cd ~/sortieranlage && $ANDERE_STOPPEN; $ALLES_AUS_PY" | Out-Null }; Weiter }
        "11" {
                 if ((Pi-Pruefen) -and (Ja-Abfrage "9 V ausgeschaltet? Pi jetzt herunterfahren?")) {
                     Pi-Befehl "cd ~/sortieranlage && $ANDERE_STOPPEN; $ALLES_AUS_PY" | Out-Null
                     Info "Gleich fragt der Pi nach seinem Passwort (sudo) - eintippen, es wird nicht angezeigt."
                     Pi-Befehl "sudo shutdown now" -Interaktiv | Out-Null
                     Info "Nach ca. 30 s ist der Pi aus (gruene LED blinkt nicht mehr). Dann Stecker ziehen."
                     $script:Pi = $null
                 }
                 Weiter }
        default { }
    }
}
