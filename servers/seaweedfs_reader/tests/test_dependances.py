"""Tests de vérification des dépendances du projet seaweedfs_reader."""

import importlib
import os
import sys

import pytest


REQUIREMENTS_PATH = os.path.join(
    os.path.dirname(__file__), "..", "requirements.txt"
)


def _read_requirements() -> str:
    """Lit le fichier requirements.txt et retourne son contenu."""
    with open(REQUIREMENTS_PATH, "r", encoding="utf-8") as f:
        return f.read()


class TestContenuRequirementsTxt:
    """Vérifie que requirements.txt contient les bonnes contraintes."""

    def test_fichier_existe(self):
        """Le fichier requirements.txt doit exister."""
        assert os.path.isfile(REQUIREMENTS_PATH), (
            f"Le fichier {REQUIREMENTS_PATH} n'existe pas."
        )

    def test_constraint_mcp(self):
        """requirements.txt doit contenir la contrainte mcp>=1.2,<2."""
        contenu = _read_requirements()
        assert "mcp>=1.2,<2" in contenu, (
            "requirements.txt ne contient pas 'mcp>=1.2,<2'"
        )

    def test_constraint_httpx(self):
        """requirements.txt doit contenir la contrainte httpx>=0.27,<1."""
        contenu = _read_requirements()
        assert "httpx>=0.27,<1" in contenu, (
            "requirements.txt ne contient pas 'httpx>=0.27,<1'"
        )

    def test_seules_deux_lignes_actives(self):
        """requirements.txt ne doit contenir que les deux dépendances (lignes non vides)."""
        contenu = _read_requirements()
        lignes_actives = [
            line.strip()
            for line in contenu.splitlines()
            if line.strip() and not line.strip().startswith("#")
        ]
        assert len(lignes_actives) == 2, (
            f"requirements.txt doit contenir exactement 2 dépendances, "
            f"trouvé {len(lignes_actives)}: {lignes_actives}"
        )
        assert "mcp>=1.2,<2" in lignes_actives, (
            "La dépendance 'mcp>=1.2,<2' est absente."
        )
        assert "httpx>=0.27,<1" in lignes_actives, (
            "La dépendance 'httpx>=0.27,<1' est absente."
        )


class TestImports:
    """Vérifie que les imports requis fonctionnent."""

    def test_import_fastmcp(self):
        """from mcp.server.fastmcp import FastMCP doit réussir."""
        try:
            from mcp.server.fastmcp import FastMCP  # noqa: F401
        except ImportError as e:
            pytest.fail(f"Impossible d'importer FastMCP : {e}")

    def test_import_httpx(self):
        """import httpx doit réussir."""
        try:
            import httpx  # noqa: F401
        except ImportError as e:
            pytest.fail(f"Impossible d'importer httpx : {e}")
