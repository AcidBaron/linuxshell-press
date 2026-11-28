# Capitolo 25 — Load balancing avanzato con HAProxy

Laboratori verificati il 28 novembre 2026 per *Noi Amministriamo Infrastrutture Linux* (Linuxshell Press).

## Ambiente

| Ruolo | VM | IP |
|---|---|---|
| HAProxy 2.8.30 | rp01 | 10.77.0.50 |
| Nginx + fcgiwrap, backend A | linux-client01 | 10.77.0.101 |
| Nginx + fcgiwrap, backend B | dhcp-client01 | 10.77.0.150 |

**VM accese:** le tre della tabella. web01 può restare spenta. Pacemaker/Corosync dei backend restano fermi: la prova è dedicata al bilanciamento, non alla HA del cluster.

**ATTENZIONE:** questi file sono *estratti incrementali*. Non sostituiscono il file /etc/haproxy/haproxy.cfg, che contiene anche i servizi dei capitoli precedenti. Prima di aggiungere un blocco, verificare che non sia già presente. Backup, validazione con haproxy -c e reload sono obbligatori.

## Materiali

- [Frontend leastconn 8081](config/haproxy-ch25.cfg): include la variante roundrobin iniziale.
- [Estensioni HAProxy 8082–8086 e 8444](config/haproxy-ch25-avanzato.cfg): cookie, weighted, rate limit, app health, timeout, HTTPS.
- [Location Nginx Fibonacci](config/nginx-fibonacci-location.conf) e [script Fibonacci](linux/ch25-fibonacci.py) installati su entrambi i backend.
- [Location Nginx app-health](config/nginx-app-health-location.conf) e [script CGI app-health](linux/ch25-app-health.py) da installare su entrambi i backend.
- [Procedura iniziale](procedure/01-laboratorio-validato.md) per Round Robin e Least Connections.
- [Prove avanzate e risultati](procedure/02-laboratori-avanzati.md).
- [Rollback e pulizia](rollback/README.md).

## Matrice delle prove

| Porta | Funzione | Risultato osservato |
|---|---|---|
| 8081 | Round Robin; poi Least Connections | 5 A/5 B statiche; 3 A/3 B durante carico simultaneo |
| 8082 | Session persistence cookie | 6/6 richieste stabili per client; failover e ritorno |
| 8083 | Weighted roundrobin 3:1 | 15 A e 5 B su 20 richieste |
| 8084 | Rate limiting per IP | 50 HTTP 200 e 10 HTTP 429; recupero dopo 12 s |
| 8085 | Health check applicativo | HTTP 503 su A, solo B servito; ripristino 3 A/3 B; downtime A 55 s |
| 8086 | Timeout server 3 s | Fibonacci HTTP 504 in 3,001801 s; dalla 8081 HTTP 200 in 6,321329 s |
| 8444 | TLS terminato da HAProxy | TLS 1.3, HTTP/2, CA verificata, 5 A/5 B |

La porta 8443 dei capitoli precedenti resta invariata. Il traffico tra HAProxy e Nginx resta HTTP, non HTTPS end-to-end. Il test applicativo verifica un flag e la presenza dello script CGI, non un calcolo Fibonacci reale.

## Checkpoint finale

Su rp01: /etc/haproxy/haproxy.cfg.ch25-tls-lb-validated (CH25-TLS-LB-VALIDATED PASS). Conservare anche i checkpoint intermedi e la configurazione precedente; non pubblicare file completi, chiavi private, password o certificati PEM contenenti chiavi.

La documentazione operativa completa destinata al lettore rimane nel libro; GitHub fornisce i materiali a supporto.
