# Capitolo 25 — Prove avanzate, eseguite il 28/11/2026

## Prerequisiti

Accendere rp01, linux-client01 (backend A), dhcp-client01 (backend B). Mantenere fermi Pacemaker e Corosync; Nginx e fcgiwrap devono essere operativi su A e B. Preservare configurazioni dei capitoli precedenti. Il file [haproxy-ch25-avanzato.cfg](../config/haproxy-ch25-avanzato.cfg) contiene *solo* blocchi aggiuntivi: applicarli progressivamente e **una sola volta**, dopo backup, validazione e reload.

Per aggiungere i blocchi a un'installazione esistente su rp01, prima controllare che i loro nomi non siano già in uso e scaricare il file dal repository con strumenti di fiducia. La procedura del libro riporta tutti i comandi tee effettivamente adoperati per ciascuna fase.

## Sessioni persistenti — 8082

Configurazione: cookie CH25SRV insert indirect nocache httponly, associati A e B. Due cookie jar distinti hanno mantenuto 6/6 risposte dal server di ciascun client. Fermando Nginx B, il cookie B ha consentito il failover su A; riavviando Nginx B, il cookie originale ha nuovamente raggiunto B.

Esempio su rp01 (dopo avere creato i jar con una prima richiesta -c/-b):

~~~bash
curl -fsS -c /tmp/ch25-client1.cookies -b /tmp/ch25-client1.cookies http://127.0.0.1:8082/backend.txt
for i in $(seq 1 6); do curl -fsS -b /tmp/ch25-client1.cookies http://127.0.0.1:8082/backend.txt; done
~~~

## Weighted Round Robin — 8083

Con peso 3 su A e 1 su B, venti richieste statiche hanno prodotto 15 risposte da A e 5 da B.

~~~bash
for i in $(seq 1 20); do curl -fsS http://127.0.0.1:8083/backend.txt; done | sort | uniq -c
~~~

## Rate limiting — 8084

Stick-table per IP, finestra 10s, soglia >50: su 60 richieste rapide 50 HTTP 200 e 10 HTTP 429, dopo 12 secondi HTTP 200. L'indirizzo 127.0.0.1 era presente nella stick-table con http_req_rate(10000)=1 al successivo controllo. Per test ripetuti lasciare scadere la finestra precedente. Con NAT condiviso la soglia vale per IP sorgente visto da HAProxy.

## Health check L7 — 8085

Su **entrambi** i backend installare [ch25-app-health.py](../linux/ch25-app-health.py) come /usr/lib/cgi-bin/ch25-app-health.py, renderlo eseguibile, aggiungere [la location](../config/nginx-app-health-location.conf) nel blocco server già esistente /etc/nginx/sites-available/ch23-ha. Validare con sudo nginx -t, ricaricare e verificare curl -si http://127.0.0.1/app-health -> HTTP 200.

Su linux-client01:

~~~bash
sudo touch /run/ch25-app-unhealthy
curl -si http://127.0.0.1/app-health
~~~

Atteso: HTTP 503. Su rp01 dopo circa 5 secondi:

~~~bash
sleep 5
for i in $(seq 1 6); do curl -fsS http://127.0.0.1:8085/backend.txt; done
~~~

Tutte le risposte osservate: backend B. **Ripristinare obbligatoriamente** il nodo A:

~~~bash
# linux-client01
sudo rm -- /run/ch25-app-unhealthy
curl -si http://127.0.0.1/app-health
# rp01
sleep 5
for i in $(seq 1 6); do curl -fsS http://127.0.0.1:8085/backend.txt; done
~~~

Risultato: HTTP 200 locale e 3 risposte A/3 B. HAProxy show stat: entrambi UP/L7OK/200; downtime A 55 s, B 0 s. La sonda didattica verifica la presenza dello script Fibonacci e il flag, **non** il suo calcolo reale.

## Timeout applicativo — 8086

Backend con timeout server 3s. Confronto su rp01:

~~~bash
curl -sS -w '\nHTTP %{http_code} - Tempo %{time_total}s\n' http://127.0.0.1:8086/backend.txt
curl -sS -o /tmp/ch25-timeout-response.txt -w 'HTTP %{http_code} - Tempo %{time_total}s\n' http://127.0.0.1:8086/fibonacci
cat /tmp/ch25-timeout-response.txt
curl -fsS -w '\nHTTP %{http_code} - Tempo %{time_total}s\n' http://127.0.0.1:8081/fibonacci
~~~

Osservati HTTP 200 in 0,000755 s (file statico), HTTP 504 in 3,001801 s (Fibonacci su 8086), HTTP 200 in 6,321329 s (Fibonacci su 8081). I server del backend timeout erano entrambi UP/L7OK/200. Il timeout limita l'attesa del proxy: non garantisce l'arresto del processo Python.

## TLS terminato da HAProxy — 8444

Prerequisiti già esistenti su rp01: /etc/haproxy/certs/crt-list.txt e PEM per sito1.lab.test / sito2.lab.test; CA radice pubblica /etc/ssl/linuxshell-lab-ca/certs/linuxshell-lab-ca.crt. Non inserire questi PEM nel repository: possono contenere chiavi private. Il collegamento rp01→Nginx continua in HTTP sulla LAB-LAN.

Test definitivo, **senza -k**:

~~~bash
curl -v --noproxy '*' \
    --cacert /etc/ssl/linuxshell-lab-ca/certs/linuxshell-lab-ca.crt \
    --resolve sito1.lab.test:8444:127.0.0.1 \
    https://sito1.lab.test:8444/backend.txt

for i in $(seq 1 10); do
    curl -fsS --noproxy '*' \
        --cacert /etc/ssl/linuxshell-lab-ca/certs/linuxshell-lab-ca.crt \
        --resolve sito1.lab.test:8444:127.0.0.1 \
        https://sito1.lab.test:8444/backend.txt
done | sort | uniq -c
~~~

Osservati TLS 1.3, HTTP/2, subjectAltName corrispondente a sito1.lab.test, SSL certificate verify ok, 5 risposte A e 5 B. Senza --cacert curl falliva (errore 60): radice della PKI privata non installata nel trust store di rp01. Non è stato necessario installarla globalmente.

## Checkpoint

Su rp01, tutti validati: haproxy.cfg.ch25-apphealth-validated, haproxy.cfg.ch25-timeout-validated, haproxy.cfg.ch25-tls-lb-validated (finale). Il backup prima di TLS è haproxy.cfg.ch25-pre-tls.bak. Vedere [rollback](../rollback/README.md). Non riavviare Pacemaker/Corosync solo per questo capitolo.
