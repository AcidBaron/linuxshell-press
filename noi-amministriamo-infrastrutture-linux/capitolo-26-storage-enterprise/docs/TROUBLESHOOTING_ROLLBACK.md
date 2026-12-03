# Troubleshooting realmente incontrato e rollback

**Fuori dalla procedura principale:** questi errori sono registrati per aiutare il lettore, non per far ripetere i tentativi falliti.

## NFSv4.2 — mount bloccato nonostante TCP 2049 disponibile

I test con `tcpdump` hanno mostrato handshake TCP, richiesta NFS NULL e risposta positiva; `strace` ha mostrato il processo in attesa dentro `mount()`. Nel client `rpc.gssd` riportava attese e mancanza di credenziali. Il test di causa/effetto è stato ripetuto: con `rpc-gssd` attivo il montaggio scadeva, fermandolo il montaggio `sec=sys` riusciva.

**Solo dopo avere escluso mount NFS Kerberos già presenti**, nel banco è stato applicato:

```bash
findmnt -t nfs,nfs4
grep -nE 'nfs|krb5' /etc/fstab
sudo systemctl mask --now rpc-gssd.service
```

Verificare un montaggio `sec=sys`, poi automount e riavvio. Non mascherare `rpc-gssd` su macchine che dipendono da NFS Kerberos. Rollback: `sudo systemctl unmask rpc-gssd.service`; `sudo systemctl start rpc-gssd.service`.

## Garage — chiave RPC rifiutata

Garage 2.6.0 ha richiesto il segreto RPC leggibile esclusivamente dal proprietario (0600), rifiutando il precedente 0640:

```bash
sudo chown garage:garage /etc/garage/rpc-secret
sudo chmod 600 /etc/garage/rpc-secret
sudo systemctl restart garage.service
sudo systemctl is-active garage.service
```

Non aggirare il controllo con `GARAGE_ALLOW_WORLD_READABLE_SECRETS`.

## S3 grafico — timeout Windows e porta HTTPS

La GUI Cyberduck con profilo HTTPS 443 non era compatibile con Garage HTTP 3900; il profilo giusto era **S3 (HTTP)**. Il client Windows `10.77.0.254` necessitava inoltre di una regola UFW distinta dal client Ubuntu `10.77.0.101`, limitata a TCP 3900.

## Rollback generale

Identificare prima le regole UFW con `sudo ufw status numbered`, rimuovere soltanto le regole introdotte dal banco; preservare Samba e VPN. Per NFS, rimuovere soltanto la riga specifica CH26 da `/etc/fstab`, ricaricare systemd ed eseguire uno smontaggio controllato. Per Garage fermare il servizio con `sudo systemctl disable --now garage.service`, senza cancellare i dati. Non spostare o cancellare manualmente VHDX e AVHDX collegati ai checkpoint. I checkpoint non sono backup.
