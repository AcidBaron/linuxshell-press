# Sequenza editoriale minima — Capitolo 26

30 passi essenziali, numerati CH26-01…CH26-30. Non equivalgono ai 192 passi originali: questi includevano diagnosi, errori e ripetizioni. I riferimenti ai passi originali sono riportati quando certi; **gli errori non appartengono alla sequenza principale**, bensì al troubleshooting.

| ID | Operazione funzionante | Dove | Passi laboratorio |
|---|---|---|---|
| CH26-01 | Controllare VM, spazio host e checkpoint; arrestare regolarmente `files01` | Windows + server | banco iniziale |
| CH26-02 | Verificare slot SCSI libero, creare VHDX dinamico 20 GiB e collegarlo | Windows PowerShell | banco iniziale |
| CH26-03 | Avviare Ubuntu e identificare con certezza il disco dati vuoto | server | banco iniziale |
| CH26-04 | Creare GPT, partizione ed ext4 `CH26_DATA` | server | banco iniziale |
| CH26-05 | Configurare UUID in `fstab`, montare e verificare | server | banco iniziale |
| CH26-06 | Verifica lettura/scrittura e persistenza dopo riavvio | server | banco iniziale |
| CH26-07 | Arresto pulito e checkpoint block storage | Windows | banco iniziale |
| CH26-08 | Installare NFS server, preparare share e UID/GID | server | banco NFS |
| CH26-09 | Configurare export NFSv4.2 e verificarlo | server | banco NFS |
| CH26-10 | Aprire TCP 2049 solo al client Ubuntu | server | banco NFS |
| CH26-11 | Installare client NFS e verificare dipendenze NFS Kerberos | client | banco NFS |
| CH26-12 | Se appropriato, mascherare solo `rpc-gssd` | client | 92–95 |
| CH26-13 | Inserire automount systemd in `fstab` e attivarlo | client | 96–101 |
| CH26-14 | Verificare lettura/scrittura e reboot client | entrambi | 86–88, 102–104 |
| CH26-15 | Checkpoint Standard client/server NFS | Windows | 105–107 |
| CH26-16 | Controllare risorse, porte e creare spazio Garage separato | server | 108–112 |
| CH26-17 | Scaricare, controllare e installare Garage 2.6.0 | server | 113–115 |
| CH26-18 | Creare utente di servizio e directory protette | server | 116–118 |
| CH26-19 | Generare segreto RPC leggibile solo da garage (0600) | server | 119–120, 127 |
| CH26-20 | Creare TOML e servizio systemd, avviare e verificare | server | 121–126, 128–129 |
| CH26-21 | Identificare nodo, assegnare layout e applicare versione corretta | server | 130–135 |
| CH26-22 | Abilitare al boot, creare bucket, chiave e permessi RW | server | 136–141 |
| CH26-23 | Aprire TCP 3900 al client, verificare risposta HTTP | entrambi | 142–144 |
| CH26-24 | Installare AWS CLI v2 e profilo isolato con segreti protetti | client | 145–150 |
| CH26-25 | Upload, download, hash, elenco e cancellazione selettiva | client | 151–156 |
| CH26-26 | Persistenza dopo reboot Garage e checkpoint S3 | entrambi + Windows | 157–162 |
| CH26-27 | Token admin e tunnel SSH per Garage Web Admin | server + Windows | 180–181 e GUI |
| CH26-28 | Installare Cyberduck e profilo S3 (HTTP) porta 3900 | Windows | 182–187 |
| CH26-29 | UFW Windows host `10.77.0.254`, conferma connessione | server + Windows | 188–190 |
| CH26-30 | Navigazione bucket e upload grafico in Cyberduck | Windows | 191–192 |

## Esempio: CH26-02 deve essere eseguibile, non descrittivo

**Dove:** PowerShell sull'host Windows; `files01` deve risultare `Off`; SCSI 0:1 libero, VHDX ancora assente.

```powershell
$vm = 'files01'
$vhd = 'M:\Hyper-V\StorageLab\files01\ch26-storage-data.vhdx'
Get-VM -Name $vm | Select-Object Name, State
Get-VMHardDiskDrive -VMName $vm |
    Format-Table ControllerType,ControllerNumber,ControllerLocation,Path
Test-Path $vhd
```

**STOP** se VM non spenta, slot già occupato, percorso esistente o disco non identificato. Solo se queste precondizioni sono confermate:

```powershell
New-Item -ItemType Directory -Force -Path (Split-Path $vhd) | Out-Null
New-VHD -Path $vhd -Dynamic -SizeBytes 20GB
Add-VMHardDiskDrive -VMName $vm -ControllerType SCSI `
    -ControllerNumber 0 -ControllerLocation 1 -Path $vhd
Get-VMHardDiskDrive -VMName $vm |
    Format-Table ControllerType,ControllerNumber,ControllerLocation,Path
```

**Atteso:** il VHDX dati è collegato allo slot SCSI previsto, senza alterare dischi di sistema o catene dei checkpoint.

**Prima del DOCX:** sviluppare ciascuno dei 30 passi nello stesso modo, con comandi effettivi, verifica, eventuale arresto e rollback. Per download usare [fonti ufficiali](DOWNLOAD_UFFICIALI.md).
