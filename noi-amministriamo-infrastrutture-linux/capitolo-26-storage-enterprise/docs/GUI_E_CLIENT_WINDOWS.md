# Garage Web Admin e Cyberduck — prove reali del 2 dicembre 2026

## Amministrazione Garage

Sul server `files01` la Admin API è vincolata a `127.0.0.1:3903`. Dal PC Windows aprire PowerShell:

```powershell
ssh -N -L 3903:127.0.0.1:3903 labadmin@10.77.0.20
```

Con la sessione SSH aperta, visitare `http://127.0.0.1:3903/ui/`. Generare un token amministrativo **distinto dalle chiavi S3**; non inviarlo in chat e non pubblicarlo:

```bash
sudo sh -c 'umask 077; garage -c /etc/garage.toml admin-token create ch26-web-admin --quiet > /root/ch26-garage-admin-token.txt'
sudo garage -c /etc/garage.toml admin-token list
```

Il token è un segreto amministrativo; la GUI è stata verificata nelle schermate Overview, Buckets, Nodes e Layout. Il nodo `files01` risultava healthy, con layout versione 1 e zona `lab1`.

## Cyberduck 9.6.0 su Windows

Scaricare Cyberduck da https://cyberduck.io/download/ e il profilo aggiuntivo **S3 (HTTP)** da https://docs.cyberduck.io/protocols/s3/ (installare il `.cyberduckprofile` con doppio clic se necessario). Il profilo standard Amazon S3 / Garage S3 propone HTTPS 443 e non è adatto al server HTTP del nostro banco.

- Protocollo: S3 (HTTP)
- Server: `10.77.0.20`
- Porta: `3900`
- Credenziali: Access Key ID e Secret Access Key di `ch26-lab-client`, **non** token Web Admin
- Bucket: `ch26-lab-storage`

L'host Windows `10.77.0.254` deve essere autorizzato nel firewall di `files01`:

```bash
sudo ufw allow from 10.77.0.254 to 10.77.0.20 port 3900 proto tcp comment 'CH26 Cyberduck Windows client'
sudo ufw status numbered
```

Dal PC Windows, controllare `Test-NetConnection 10.77.0.20 -Port 3900`; risultato atteso: `TcpTestSucceeded: True`. La prova ha confermato il bucket, il file da 73 byte e l'upload di un file di circa 354,6 KiB.

**Sicurezza:** il protocollo HTTP non è cifrato: limitarlo a LAN didattica controllata. Per reti non fidate utilizzare TLS o tunnel protetto. Se si disinstalla Cyberduck, rimuovere preferiti e credenziali eventualmente salvati.
