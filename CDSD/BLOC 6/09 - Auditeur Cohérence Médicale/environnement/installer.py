#
# Procédure d'installation des librairies
#
# le fichier requirements.txt doit se trouver dans le même répertoire 
# et doit contenir la liste des librairies à installer

import subprocess, sys
from pathlib import Path


def _pip_install(*args):
    return subprocess.run(
        [sys.executable, "-m", "pip", "install", "-q", "--disable-pip-version-check", *args],
        capture_output=True, text=True,
    )


def installer_requirements(fichier=None):
    # Installe tqdm et packaging s'ils manquent (utilisés par ce script)
    try:
        from tqdm import tqdm
        from packaging.requirements import Requirement
    except ImportError:
        _pip_install("tqdm", "packaging")
        from tqdm import tqdm
        from packaging.requirements import Requirement
    from importlib.metadata import version, PackageNotFoundError

    fichier = Path(fichier) if fichier else Path(__file__).parent / "requirements.txt"
    lignes = [
        l.strip() for l in fichier.read_text(encoding="utf-8").splitlines()
        if l.strip() and not l.strip().startswith(("#", "-"))
    ]

    resultats = []
    barre = tqdm(
        total=len(lignes),
        file=sys.stdout,  # même flux que les print : plus de doublons
        bar_format="{desc} ({n_fmt}/{total_fmt}) |{bar}| {percentage:3.0f}%",
    )

    for ligne in lignes:
        nom = Requirement(ligne).name
        barre.set_description_str(f"Librairie en cours d'installation : {nom}")
        barre.refresh()

        res = _pip_install(ligne)
        if res.returncode == 0:
            try:
                resultats.append(f"✅ {nom} {version(nom)}")
            except PackageNotFoundError:
                resultats.append(f"✅ {nom} (version inconnue)")
        else:
            erreur = res.stderr.strip().splitlines()[-1] if res.stderr.strip() else ""
            resultats.append(f"❌ {nom} : échec {erreur}")

        barre.update(1)

    barre.set_description_str("Installation terminée")
    barre.refresh()
    barre.close()

    print()
    print("\n".join(resultats))


if __name__ == "__main__":
    installer_requirements()