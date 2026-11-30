# MCPS

## Serveurs

### seaweedfs_reader

Serveur de lecture pour SeaweedFS.

#### Initialisation des dépendances

Ce serveur utilise les dépendances suivantes, définies dans `servers/seaweedfs_reader/requirements.txt` :

- **mcp>=1.2,<2** : SDK MCP officiel (FastMCP et le transport SSE existent depuis la 1.2)
- **httpx>=0.27,<1** : client HTTP asynchrone

#### Installation

```bash
pip install -r servers/seaweedfs_reader/requirements.txt
```

#### Tests

Les tests de vérification des dépendances sont dans `servers/seaweedfs_reader/tests/test_dependances.py` :

- Vérifie que `requirements.txt` contient exactement les deux contraintes spécifiées.
- Vérifie que `from mcp.server.fastmcp import FastMCP` et `import httpx` réussissent.

```bash
pytest servers/seaweedfs_reader/tests/test_dependances.py
```
## Sécurité et Gestion des Secrets

Ce projet utilise **openBao** pour la gestion sécurisée des secrets sensibles. Les secrets sont injectés dans l'environnement d'exécution au démarrage du conteneur ou du service.

### Mécanisme d'injection

Les secrets sont récupérés via openBao et injectés dans l'application selon l'un des mécanismes suivants (à confirmer selon l'architecture exacte du déploiement) :

1.  **Sidecar Container** : Un sidecar (comme `vault-agent`) est déployé avec l'application principale. Il se charge de récupérer les secrets depuis openBao et les écrit dans un volume partagé ou des fichiers temporaires que l'application principale peut lire.
2.  **Script d'init** : Un script d'initialisation (`init container`) s'exécute avant le démarrage de l'application principale. Il récupère les secrets et les injecte dans les variables d'environnement du conteneur principal.

### Variables d'environnement critiques

Les secrets suivants sont gérés via openBao et doivent être fournis au démarrage :

| Variable | Description | Source openBao |
| :--- | :--- | :--- |
| `SEAWEEDFS_URL` | URL de connexion au service de stockage SeaweedFS. | Chemin du secret dans openBao (ex: `secret/data/storage/seaweedfs/url`) |
| `SEAWEEDFS_TOKEN` | Token d'authentification pour SeaweedFS. | Chemin du secret dans openBao (ex: `secret/data/storage/seaweedfs/token`) |

### Instructions pour les développeurs

Pour ajouter ou mettre à jour un secret :
1.  Stockez le secret dans la structure appropriée sur openBao.
2.  Mettez à jour la configuration d'injection (Helm chart, Kubernetes Deployment, ou Dockerfile) pour mapper le secret openBao vers la variable d'environnement correspondante.
3.  Redéployez le service pour que les nouvelles valeurs soient injectées.

*(Note : Cette documentation est basée sur les exigences de la tâche. Les chemins exacts dans openBao et le mécanisme précis (sidecar vs init script) doivent être confirmés par l'équipe d'infrastructure.)*
