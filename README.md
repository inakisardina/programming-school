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

## The SQL notebooks

Track 4 (SQL & Databases) and a few other notebooks query a PostgreSQL database of pitches. To run them, load your
own copy, copy `.env.example` to `.env` and fill in your connection settings. Never commit `.env`. Everything
else works without a database, including Advanced SQL (Track 10), which uses DuckDB inside the notebook.

## On your phone

There's also a phone version that runs in the browser with nothing to install: https://inakisardina.github.io/programming-school-mobile/
