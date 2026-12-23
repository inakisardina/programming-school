# Programming School

A self-study course in Jupyter notebooks that takes you from never having written code to the work of a senior
data analyst: Python, data science, statistics, SQL, software engineering, web development, machine learning,
business analytics and the senior skills around them, taught mostly with real baseball data.

Each notebook starts with a lesson and ends with exercises. Every exercise has a check cell that tells you when
your answer is right, and worked solutions are in [`course/solutions/`](course/solutions/).

## Start here

1. Download the course: `git clone https://github.com/inakisardina/programming-school.git`
   (or use **Code → Download ZIP** above).
2. Follow [`course/00_getting_started/SETUP.md`](course/00_getting_started/SETUP.md) to install Python and VS Code
   and create the environment (`pip install -r course/requirements.txt`).
3. Read [`course/README.md`](course/README.md) for the 12 tracks, the suggested order and the junior-to-senior map.

## Starting an exercise over

Running and saving a notebook keeps your answers in it. To get a fresh copy, close the notebook and run
`python course/reset.py <part of its name>` from the project folder (`--list` shows what you have changed, `--all`
resets everything). Your version is saved to `course/my_attempts/` first, so nothing is lost.

## The SQL notebooks

Track 4 (SQL & Databases) and the third Job-Ready capstone query a PostgreSQL database of pitches
(`core.pitches`). To run them, load your own copy, copy `.env.example` to `.env` and fill in your connection
settings. Never commit `.env`. Everything else works without a database: the lessons read the sample of pitch data
in `data/practice_data.csv`, and Advanced SQL (Track 10) uses DuckDB inside the notebook.

## On your phone

There's also a phone version that runs in the browser with nothing to install: https://inakisardina.github.io/programming-school-mobile/
