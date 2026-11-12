# TP pour le cours d'éléments finis

Ce dossier contient les supports pratiques pour les TPs du cours de méthode des éléments finis.
Les TPs utilisent **Jupyter Notebook** pour une approche interactive (visualisation des maillages, solutions, etc.).

## Sommaire / Table of Contents
- [Installation du TP (en français)](#installation)
- [Installation du git : Prerequisites & Setup (in english)](#️-prerequisites)

## Installation

Choisissez **une seule** des méthodes ci-dessous.

- [Avec Visual Studio Code](#avec-visual-studio-code-recommandé) (**recommandé**)
- [En ligne de commande avec `venv`](#en-ligne-de-commande-avec-venv-utilisateur-avancé) (utilisateur avancé)
- [En ligne de commande avec `conda`](#en-ligne-de-commande-avec-conda-utilisateur-avancé) (utilisateur avancé)
- [En ligne de commande avec `uv`](#en-ligne-de-commande-avec-uv-utilisateur-avancé) (utilisateur avancé)

### Avec Visual Studio Code (recommandé)

Première installation

1. Installez [Python](https://www.python.org/downloads/) (la dernière version stable ≥ 3.12).
2. Installez [Visual Studio Code](https://code.visualstudio.com/).
3. Ouvrez le dossier du TP dans VSCode (`Fichier > Ouvrir le dossier...`).
4. Désactivez toutes les extensions, puis installez :

   - `ms-python.python` (support Python)
   - `ms-toolsai.jupyter` (support Jupyter)

5. Ouvrez la palette de commandes (`Ctrl+Shift+P` ou `Cmd+Shift+P`), puis exécutez :

   - `Python: Créer un environnement...` ;
   - Sélectionnez `Venv > Python 3.x.y > requirements.txt > OK`.

6. Sélectionnez l'interpréteur :

   - `Python: Sélectionner un interpréteur...` ;
   - Choisissez `Python 3.x.y (.venv)`.

7. **Vérifiez l'installation** :

   - Ouvrez `test.ipynb` et exécutez toutes les cellules.
   - Si on vous demande de choisir un noyau (_kernel_), sélectionnez celui dans `.venv`.
   - Vérifiez que le résultat correspond à `test.pdf` (l'ordre des nombres peut varier).

**Note :** Pour les prochaines sessions, il suffit d'ouvrir le dossier dans Visual Studio Code et de sélectionner l'interpréteur `.venv`.

---

### En ligne de commande avec `venv` (utilisateur avancé)

Première installation

1. Installez [Python](https://www.python.org/downloads/) (la dernière version stable ≥ 3.12).
2. Placez-vous dans le dossier du TP :
   ```
   cd /chemin/vers/TP-python
   ```
3. Créez et activez l'environnement virtuel :
   ```
   python3 -m venv .venv
   source .venv/bin/activate  # Linux/Mac
   .\.venv\Scripts\activate   # Windows (PowerShell)
   ```
4. Installez les dépendances :
   ```
   pip install -r requirements.txt
   ```
5. Démarrez JupyterLab :
   ```
   jupyter-lab
   ```
6. **Vérifiez l'installation** :

   - Ouvrez `test.ipynb` et exécutez toutes les cellules.
   - Vérifiez que le résultat correspond à `test.pdf`.

**Note :** Pour les prochaines sessions, il suffit de faire : `cd /chemin/vers/TP-python`, activer l'environnement, puis lancer `jupyter-lab`.

---

### En ligne de commande avec `conda` (utilisateur avancé)

Première installation

1. Installez [conda](https://docs.conda.io/projects/conda/) ou [micromamba](https://mamba.readthedocs.io/en/latest/installation/micromamba-installation.html).
2. Placez-vous dans le dossier du TP :
   ```
   cd /chemin/vers/TP-python
   ```
3. Créez un environnement avec les dépendances de base :
   ```
   conda env create -f environment.yml
   ```
4. Activez l'environnement :
   ```
   conda activate tp-python
   ```
5. Démarrez JupyterLab :
   ```
   jupyter-lab
   ```

6. **Vérifiez l'installation** :

   - Ouvrez `test.ipynb` et exécutez toutes les cellules.
   - Vérifiez que le résultat correspond à `test.pdf`.

**Note :** Pour les prochaines sessions, il suffit de faire : `cd /chemin/vers/TP-python`, activer l'environnement, puis lancer `jupyter-lab`.

---

### En ligne de commande avec `uv` (utilisateur avancé)

Première installation

1. Installez [`uv`](https://docs.astral.sh/uv/getting-started/installation/) (suivez les instructions pour votre système).
2. Placez-vous dans le dossier du TP :
   ```
   cd /chemin/vers/TP-python
   ```
3. Installez les dépendances **non-dev** :
   ```
   uv sync
   ```
4. Démarrez JupyterLab :
   ```
   uv run jupyter-lab
   ```

5. **Vérifiez l'installation** :

   - Ouvrez `test.ipynb` et exécutez toutes les cellules.
   - Vérifiez que le résultat correspond à `test.pdf`.

**Note :** Pour les prochaines sessions, il suffit de faire : `cd /chemin/vers/TP-python` puis `uv run jupyter-lab`.

--- 

## 🛠️ Prerequisites

⚠️ Access Note: This repository is private. You must send your GitHub username to github.com/doriancollinet to be added as a collaborator before you can clone the project or push your changes.

Before you start, make sure you have the following installed on your Windows machine:
1. **Python 3**
2. **Git for Windows** (Ensure you selected "Use Visual Studio Code as Git's default editor" during installation)
Download the installer on the following link (Standalone installer, and usually "Git for Windows/x64 Setup"):

    https://git-scm.com/install/
    
    Then run the installer. Be careful, you have to select some specific options :
    - Selected "Use Visual Studio Code as Git's default editor",
    - Check "Override the default branch name for new repositories" and specify "main",
    - Check "Git from the command line and also from 3-rd party software",
    - Check "Checkout Windows-style, commit Unix-style line endings",
    - Check "Use MinTTY (...)",
    - Check "Merge".

3. **Visual Studio Code (VS Code)**


---

## ⚙️ Initial Setup (To be done only once)

Open the directory where you want the project to be (later a new directory will be created here for all the python code), Open **VS Code**, open a new **Git Bash** terminal, then follow these steps:

**1. Clone the repository**

Download the project to your local machine:

    git clone https://github.com/doriancollinet/IPT_ShakenSodaSyndrome.git
    cd IPT_ShakenSodaSyndrome

**2. Create the virtual environment**

We use a virtual environment to keep our library versions synchronized and avoid conflicts. Use VS Code to create a .venv environment :
- Ctrl + Shift + P,
- Then use the recommended option.

*(You should see `(.venv)` appear at the beginning of your terminal prompt).*

**3. Install the dependencies**

Install the exact library versions required for this project:

    pip install -r requirements.txt

---

## 🔄 Daily Workflow

Always use a **Git Bash** terminal with your `(.venv)` activated.

### 1. Before you start coding (Sync)
Always pull the latest changes from the team before making your own:

    git pull

### 2. After you finish coding (Save & Share)
Send your work to the shared repository:

    git add .
    git commit -m "Add a short, descriptive message of what you changed"
    git push

---

## 📦 Adding a New Library

If you need to install a new library (e.g., `scipy`) while working, follow this procedure so everyone else gets it too:

1. Install it in your active environment:

    pip install scipy

2. Update the "recipe" file:

    pip freeze > requirements.txt

3. Share the updated file with the team:

    git add requirements.txt
    git commit -m "Add scipy to requirements"
    git push

*(Your teammates will just need to run `git pull` and `pip install -r requirements.txt` to get the new library).*
