# Setting up from scratch

This guide takes you from a computer with nothing installed to running the first notebook. It takes about 30 minutes.
If something goes wrong, check [Troubleshooting](#troubleshooting) at the end.

You'll install three things:

| Tool | What it is | Why you need it |
|---|---|---|
| **Python** | the language and its interpreter | runs all the code in the course |
| **VS Code** | a code editor | where you open notebooks, write code and use the terminal |
| **git** | version control | saves the history of your work; Job-Ready 05 teaches it |

## 1. Install Python

You need Python 3.10 or newer (3.12 or 3.13 is best).

- **Windows:** download the installer from [python.org/downloads](https://www.python.org/downloads/). On the first
  screen of the installer, **tick "Add python.exe to PATH"** before clicking Install. This is the step people miss most.
- **macOS:** download the macOS installer from [python.org/downloads](https://www.python.org/downloads/) and run it.
  (If you already use Homebrew, `brew install python` also works.)
- **Linux:** Python is usually installed already. If not, use your package manager, for example
  `sudo apt install python3 python3-venv python3-pip`.

Check it worked: open a terminal (Windows: **PowerShell** from the Start menu; macOS: **Terminal** from Spotlight)
and type:

```
python --version
```

On macOS and Linux, type `python3 --version` instead. You should see `Python 3.x.y`.

## 2. Install VS Code and its extensions

1. Download and install VS Code from [code.visualstudio.com](https://code.visualstudio.com/).
2. Open it, click the **Extensions** icon on the left (four squares), and install **Python** and **Jupyter**, both
   published by Microsoft.

## 3. Install git

- **Windows:** download from [git-scm.com/downloads](https://git-scm.com/downloads) and accept the default options.
- **macOS:** type `git --version` in Terminal. If it isn't installed, macOS offers to install it.
- **Linux:** `sudo apt install git` (or your distribution's equivalent).

Then tell git who you are (it records this in every commit you make):

```
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

## 4. Open the course folder

Put the project folder somewhere permanent, like `Documents/programming_school`, then in VS Code use
**File → Open Folder** and choose it. Everything else happens inside this window.

## 5. Create the virtual environment

A virtual environment (`.venv`) is a private Python for this project, so its packages don't clash with anything else.
Getting Started 02 explains them properly; for now, follow the steps.

Open a terminal inside VS Code with **Terminal → New Terminal**. It opens in the project folder. Then:

**Windows (PowerShell):**

```
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r course/requirements.txt
```

**macOS / Linux:**

```
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r course/requirements.txt
```

After activation, your terminal prompt starts with `(.venv)`. Installing the packages takes a few minutes.

## 6. Open the first notebook

1. In VS Code's file list, open `course/00_getting_started/01_how_python_and_notebooks_work.ipynb`.
2. Click **Select Kernel** (top right), then **Python Environments**, and choose the one that mentions `.venv`.
3. Click the first code cell and press `Shift + Enter`. If you see `Hello! This line ran first.`, you're set up.

From now on, always pick the `.venv` kernel when a notebook asks.

## 7. Optional: the database (Track 4)

Track 4 and the third Job-Ready capstone query a PostgreSQL database of pitches. You need:
- PostgreSQL running with the baseball database loaded
- a `.env` file in the project folder with the connection settings that `data/baseballdb_connection.py` reads

Everything else in the course works without it. Never commit the `.env` file or share its contents: it holds a password.

## 8. Node.js (Track 7, notebooks 06-09)

The JavaScript notebooks run code with [Node.js](https://nodejs.org). Install the **LTS** version with the default
options, then **restart VS Code** so it finds the `node` and `npm` commands. Check it worked in a new terminal:

```
node --version
npm --version
```

Nothing else in the course needs Node.

## 9. PyTorch (Machine Learning 08 only)

One notebook uses [PyTorch](https://pytorch.org), a large library for neural networks. Install it when you get there, with the
virtual environment active. This version runs on any computer, without a graphics card:

```
pip install torch --index-url https://download.pytorch.org/whl/cpu
```

## Troubleshooting

| Problem | Fix |
|---|---|
| `'python' is not recognized` or `command not found` | Python isn't on your `PATH`. On Windows, rerun the installer, choose **Modify**, and tick **Add Python to environment variables**. On macOS and Linux, use `python3` |
| Typing `python` opens the Microsoft Store | Windows has a placeholder `python`. Install from python.org as above, or turn off **App execution aliases** for python in Windows Settings |
| `Activate.ps1 cannot be loaded because running scripts is disabled` | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once in PowerShell, answer `Y`, then activate again |
| VS Code doesn't list `.venv` as a kernel | Make sure you opened the project *folder* (not a single file). Then run **Python: Select Interpreter** from the command palette (`Ctrl + Shift + P`) and pick `.venv` |
| `ModuleNotFoundError` in a notebook | The notebook is using a different Python. Pick the `.venv` kernel. If it's already selected, activate the venv in the terminal and rerun `pip install -r course/requirements.txt` |
| `pip install` fails with a long compiler error | Your Python is probably too new for one package's prebuilt files. Install Python 3.12 and recreate the venv |
| A notebook can't find `data/practice_data.csv` | Open the whole project folder in VS Code, and keep the `data` folder where it is |
