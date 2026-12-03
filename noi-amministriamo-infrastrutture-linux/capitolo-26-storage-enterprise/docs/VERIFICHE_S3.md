# Verifiche API S3 con AWS CLI

Installer ufficiale: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html

```bash
cd /tmp
curl -fL --retry 3 https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip -o awscliv2-ch26.zip
unzip -q awscliv2-ch26.zip
sudo ./aws/install
aws --version
```

Configurare i file *privati* `~/.aws/ch26-garage-config` (usare esempio in `config/client/aws-config.example`) e `~/.aws/ch26-garage-credentials` (mai versionare), con permessi `600`. Esportare i percorsi:

```bash
export AWS_CONFIG_FILE="$HOME/.aws/ch26-garage-config"
export AWS_SHARED_CREDENTIALS_FILE="$HOME/.aws/ch26-garage-credentials"
```

Verificare il bucket vuoto, creare un file, caricarlo e recuperarlo:

```bash
mkdir -p ~/ch26-s3-test && cd ~/ch26-s3-test
printf 'Capitolo 26 - Verifica object storage S3\nGarage 2.6.0 - Linuxshell Press\n' > originale.txt
sha256sum originale.txt
aws --profile ch26-garage s3 cp originale.txt s3://ch26-lab-storage/originale.txt
aws --profile ch26-garage s3 ls s3://ch26-lab-storage/
aws --profile ch26-garage s3 cp s3://ch26-lab-storage/originale.txt recuperato.txt
cmp -s originale.txt recuperato.txt && echo PASS || echo FAIL
sha256sum originale.txt recuperato.txt
```

Provare cancellazione solo su oggetto temporaneo:

```bash
printf 'Test eliminazione\n' > temporaneo.txt
aws --profile ch26-garage s3 cp temporaneo.txt s3://ch26-lab-storage/temporaneo.txt
aws --profile ch26-garage s3 rm s3://ch26-lab-storage/temporaneo.txt
aws --profile ch26-garage s3 ls s3://ch26-lab-storage/
```

Infine riavviare regolarmente `files01`, verificare `systemctl is-active garage.service`, nodo healthy con `garage status`, scaricare di nuovo e confrontare SHA-256. La prova reale ha dato PASS e oggetto integro. La replica 1 non fornisce ridondanza.
