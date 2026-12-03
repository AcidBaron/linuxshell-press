# Regole vincolanti per i capitoli pratici — Linuxshell Press

Versione 2026-12-03. Queste regole si applicano **prima** della redazione del DOCX di *Noi Amministriamo Infrastrutture Linux*.

1. Ogni operazione deve dire **dove** eseguirla, **come** (comandi/clic completi), **cosa aspettarsi**, **come verificarla**, **cosa fare se fallisce** e, se necessario, **come ripristinare**.
2. Ogni download deve riportare **link ufficiale alla pagina** e, quando appropriato, **URL del pacchetto**, versione e architettura collaudate. Controllare integrità e provenienza senza confondere SHA-256 locale con autenticità.
3. Numerare progressivamente i passi indispensabili con ID editoriali (es. CH26-01…); indicare i riferimenti ai numeri del laboratorio originale quando accertabili. I numeri non devono coincidere 1:1: la sessione originale contiene prove, errori e ripetizioni.
4. La procedura principale deve seguire **solo la sequenza funzionante**. Tenere diagnostica, errori realmente incontrati e tentativi scartati in *Troubleshooting*, distinguendo causa dimostrata e ipotesi.
5. Fermarsi davanti a condizioni non verificate, soprattutto prima di operazioni distruttive su dischi, partizioni, VM e checkpoint. Non toccare altri laboratori e non modificare catene VHDX/AVHDX.
6. Indicare distintamente host Windows PowerShell, server Ubuntu, client Ubuntu. Ogni comando deve essere eseguibile nel contesto corretto.
7. Definire sigle e termini al primo uso e spiegare l'utilità di ogni tecnologia; non dare per scontati Hyper-V, SCSI, VHDX, GPT, UUID, NFS, RPC, S3, CLI, GUI.
8. Non pubblicare mai password, token amministrativi, credenziali S3, chiavi RPC o file privati. Separare file `.example` e stato del laboratorio privato.
9. Il materiale GitHub e il capitolo DOCX devono usare stessi nomi, configurazioni, versioni, ordine dei passi e risultati attesi. Il GitHub tecnico precede la stesura editoriale.
10. Prima della consegna: audit di tutti i comandi e link, revisione dell'utente, conformità alla gabbia editoriale, rendering e controllo visivo pagina per pagina.

## Scheda obbligatoria di ogni passo

**ID; riscontro nel laboratorio; sistema/utente; obiettivo; prerequisiti; operazioni complete; output atteso; comando o metodo di verifica; STOP/troubleshooting; rollback se pertinente.**

Nessuna frase come «creare un disco VHDX» o «configurare il servizio» è sufficiente senza descrivere concretamente l'operazione.
