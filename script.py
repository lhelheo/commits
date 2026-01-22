import json
import os
import subprocess
from datetime import datetime

# Carregue o arquivo salvo ou use o retorno da API
with open('heatmap.json', 'r') as f:
    data = json.load(f)

# Nome do arquivo dummy para commitar
dummy_file = "sync_log.txt"

for entry in data:
    timestamp = entry['timestamp']
    contributions = entry['contributions']

    # Converte timestamp para string formatada (ISO 8601)
    date_str = datetime.fromtimestamp(timestamp).isoformat()

    for i in range(contributions):
        # Cria um commit vazio com a data específica
        env = os.environ.copy()
        env["GIT_AUTHOR_DATE"] = date_str
        env["GIT_COMMITTER_DATE"] = date_str

        # Comando para commit vazio
        subprocess.run(
            ["git", "commit", "--allow-empty", "-m", f"Sync Gitea contribution: {timestamp}"],
            env=env,
            check=True
        )

print("Sync concluído! Agora basta dar um 'git push'.")