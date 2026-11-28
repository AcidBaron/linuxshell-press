# Capitolo 25 — Pulizia, checkpoint e rollback mirati

## Stato finale validato

Il file sparse /var/www/ch23-ha/slow.bin è **già stato rimosso su entrambi i backend**: non fa parte dell'applicazione finale. Non cancellare index.html, backend.txt o la directory /var/www/ch23-ha.

Sul bilanciatore rp01 il checkpoint conclusivo è /etc/haproxy/haproxy.cfg.ch25-tls-lb-validated (CH25-TLS-LB-VALIDATED PASS). Sono stati mantenuti anche i checkpoint delle fasi precedenti: sticky, weighted, ratelimit, apphealth e timeout. I relativi file si trovano sotto /etc/haproxy con prefisso haproxy.cfg.

## Annullare il guasto applicativo simulato

Solo su linux-client01:

~~~bash
sudo rm -f /run/ch25-app-unhealthy
curl -si http://127.0.0.1/app-health
~~~

Atteso HTTP 200, Application healthy. Il flag è stato effettivamente rimosso nel laboratorio. Non arrestare Nginx per questa operazione.

## Rollback della sola fase HTTPS 8444

Su rp01, se si vuole tornare al punto immediatamente precedente all'aggiunta del frontend 8444:

~~~bash
sudo cp -a /etc/haproxy/haproxy.cfg \
    /etc/haproxy/haproxy.cfg.ch25-before-rollback.bak
sudo cp -a /etc/haproxy/haproxy.cfg.ch25-pre-tls.bak \
    /etc/haproxy/haproxy.cfg
sudo haproxy -c -f /etc/haproxy/haproxy.cfg && \
    sudo systemctl reload haproxy
~~~

Attenzione: ripristinare il backup **solo se non vi sono modifiche successive da preservare**. Per tornare ad altre fasi scegliere il checkpoint pertinente, non un frammento dal repository. I file config/ sono parti da aggiungere alla configurazione HAProxy, mai sostituti della configurazione integrale.

## Nginx su A/B

Il sito /etc/nginx/sites-available/ch23-ha è stato esteso con /fibonacci e /app-health. Prima di ripristinare un backup, confrontare le modifiche successive, validare con sudo nginx -t e solo allora eseguire reload. Non interrompere Pacemaker/Corosync o modificare il cluster fuori dal perimetro del Capitolo 25.

## Sicurezza e pulizia

I file /tmp/ch25-client*.cookies e /tmp/ch25-timeout-response.txt sono temporanei. Rimuoverli se non servono per raccogliere evidenze. Non pubblicare /etc/haproxy/certs/*.pem, chiavi private o credenziali; i PEM del laboratorio possono contenere materiale privato.
