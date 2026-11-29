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
