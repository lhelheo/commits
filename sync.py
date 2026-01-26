import json
import os
import subprocess
from datetime import datetime

# Nome do seu arquivo de dados
JSON_FILE = 'heatmap.json'

def get_last_commit_timestamp():
    try:
        # Pega o timestamp do último commit (formato Unix)
        ts = subprocess.check_output(
            ["git", "log", "-1", "--format=%ct"],
            stderr=subprocess.STDOUT,
            shell=True
        ).decode().strip()
        return int(ts)
    except Exception:
        # Se o repositório estiver vazio ou não for um repo git
        return 0

def sync():
    if not os.path.exists(JSON_FILE):
        print(f"Erro: O arquivo {JSON_FILE} nao foi encontrado na pasta.")
        return

    with open(JSON_FILE, 'r') as f:
        data = json.load(f)

    last_sync_ts = get_last_commit_timestamp()
    print(f"Sincronizando a partir de: {datetime.fromtimestamp(last_sync_ts)}")

    # Garante que os dados estão em ordem cronológica
    data.sort(key=lambda x: x['timestamp'])

    new_commits = 0
    for entry in data:
        timestamp = entry['timestamp']

        # Pula o que já foi commitado antes
        if timestamp <= last_sync_ts:
            continue

        contributions = entry['contributions']
        date_str = datetime.fromtimestamp(timestamp).isoformat()

        for i in range(contributions):
            env = os.environ.copy()
            env["GIT_AUTHOR_DATE"] = date_str
            env["GIT_COMMITTER_DATE"] = date_str

            # Cria o commit vazio
            subprocess.run(
                ["git", "commit", "--allow-empty", "-m", f"Sync: {timestamp}"],
                env=env, check=True, capture_output=True, shell=True
            )
            new_commits += 1

    if new_commits > 0:
        print(f"Sucesso! {new_commits} novos commits criados.")
        print("Tudo pronto para o 'git push origin main'.")
    else:
        print("Nada novo para sincronizar. O gráfico ja esta atualizado.")

if __name__ == "__main__":
    sync()