# Capitolo 26 — Storage enterprise: block, NFSv4.2, Garage S3

Materiale tecnico per *Noi Amministriamo Infrastrutture Linux*, Linuxshell Press.

**Lab validato:** Hyper-V, `files01` (`10.77.0.20`), `linux-client01` (`10.77.0.101`), Windows host `10.77.0.254`, VHDX dati 20 GiB, Ubuntu 24.04, NFSv4.2, Garage v2.6.0 e AWS CLI v2.43.2. Garage Web Admin e Cyberduck 9.6.0 sono stati verificati con screenshot reali. Server S3 HTTP è previsto **solo** nella LAN didattica.

## Documentazione principale
- [Regole pre-DOCX](../REGOLE_REDAZIONALI_LABORATORI.md).
- [Sequenza indispensabile numerata CH26-01…CH26-30](docs/SEQUENZA_CONSOLIDATA.md).
- [Download ufficiali e versioni collaudate](docs/DOWNLOAD_UFFICIALI.md).

**Scelta editoriale:** 30 passi consolidati anziché copiare 192 prove, diagnostiche e tentativi di laboratorio; riferimenti ai numeri originali solo dove confermati. Per ogni passo, il DOCX espliciterà luogo, istruzioni, atteso, verifica, errore e rollback.

## Banchi confermati
1. Block storage — disco VHDX dedicato, GPT, ext4 `CH26_DATA`, `/srv/ch26-storage`, `fstab`, riavvio e checkpoint.
2. NAS NFSv4.2 — `/srv/ch26-storage/nfs-share`, `10.77.0.101` autorizzato, `sec=sys`, automount systemd, lettura/scrittura, reboot e checkpoint. `rpc-gssd` mascherato solo dopo aver verificato che il client non usasse mount NFS Kerberos.
3. Object storage — Garage 2.6.0, SQLite, replica 1, nodo `lab1` da 10 GB logici, bucket `ch26-lab-storage`, credenziali RW dedicate, API `10.77.0.20:3900`, AWS CLI, integrità SHA-256 e persistenza.
4. GUI — Garage Web Admin via tunnel SSH sulla porta 3903 (non pubblicata sulla LAN), Cyberduck con profilo **S3 (HTTP)** e porta 3900. Accesso Windows consentito in UFW solo da `10.77.0.254`.

**Sicurezza:** la replica 1 non fornisce ridondanza; i checkpoint Hyper-V non sono backup. Mai pubblicare token admin, secret key S3, keytab, `rpc-secret`, né esportazioni private.

**Stato:** procedure tecniche collaudate; il capitolo DOCX necessita della revisione didattica completa prima dell'approvazione.
