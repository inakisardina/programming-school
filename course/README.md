# Programming School

A self-paced course in Python programming, data science, statistics, machine learning, SQL, software engineering, web
development, business analytics and the senior skills around them, mostly taught with real baseball data.

Every notebook has two parts:

1. **Lessons**: short explanations, each followed by code you can run and change.
2. **Exercises**: problems at the end, each with a cell for your code and a **check cell** that tests your answer.

Worked answers for every exercise are in [`solutions/`](solutions/), which mirrors the folder structure below.

**On your phone?** [`../mobile/`](../mobile/README.md) builds a phone-friendly version of the course where the code runs
in the browser.

**Starting from zero?** Follow [`00_getting_started/SETUP.md`](00_getting_started/SETUP.md) to install everything, read
[`00_getting_started/HOW_TO_STUDY.md`](00_getting_started/HOW_TO_STUDY.md), then begin with Track 0.

## Tracks

### 0. Getting Started: [`00_getting_started/`](00_getting_started/)

For complete beginners: how the tools work, before any real programming.

| # | Notebook | Topics | Exercises |
|---|---|---|---|
| 01 | How Python and Notebooks Work | programs and the interpreter, cells and the kernel, hidden state, `help()`, `import`, which Python you're using, Markdown, shortcuts | 6 |
| 02 | Files, Folders and the Terminal | paths, the working directory, `pathlib`, terminal commands, running scripts, arguments, exit codes, environment variables, virtual environments | 7 |
| 03 | How Computers Store Data | bits and bytes, estimating data size, integer overflow, float precision, money in cents, Unicode and UTF-8, mojibake, CSVs as text, timestamps | 7 |
| 04 | Getting Unstuck | reading tracebacks, common errors, reading signatures and docs, experiments, print debugging, minimal examples, searching, using AI well, asking good questions | 6 |

Also in this folder: [`SETUP.md`](00_getting_started/SETUP.md) (installing Python, VS Code and git, with
troubleshooting) and [`HOW_TO_STUDY.md`](00_getting_started/HOW_TO_STUDY.md) (pacing, review and how to use the solutions).

### 1. Python Fundamentals: [`01_python_fundamentals/`](01_python_fundamentals/)

General programming. Start here if you can already run a notebook and are new to Python.

| # | Notebook | Topics | Exercises |
|---|---|---|---|
| 01 | Variables, Types and Expressions | `print`, variables, numbers, strings, f-strings, booleans, type conversion | 6 |
| 02 | Control Flow | `if`/`elif`/`else`, `for`, `while`, `range`, `enumerate`, `zip`, `break`/`continue` | 6 |
| 03 | Functions | `def`, `return`, arguments and defaults, scope, docstrings, `lambda`, `*args` | 7 |
| 04 | Data Structures | lists, comprehensions, tuples, dictionaries, sets, copying | 7 |
| 05 | Strings and Files | string methods, formatting, reading/writing files, `pathlib`, CSV, JSON | 6 |
| 06 | Classes and OOP | classes, `__init__`, methods, `@property`, inheritance, composition, dataclasses | 6 |
| 07 | Errors, Debugging and Testing | tracebacks, `try`/`except`, raising errors, debugging process, `assert` tests | 6 |
| 08 | Algorithms and Problem Solving | Big-O, searching, sorting, recursion, memoization, stacks/queues, hash maps | 7 |

### 2. Data Science Programming: [`02_data_science/`](02_data_science/)

The Python data stack, using the Statcast pitch data in `data/practice_data.csv` (every MLB pitch from August 1-20, 2026).

| # | Notebook | Topics | Exercises |
|---|---|---|---|
| 01 | NumPy | arrays, vectorized math, boolean masks, axes, broadcasting, random numbers, `NaN` | 7 |
| 02 | pandas Basics | loading data, selecting, filtering, sorting, new columns, `value_counts`, missing data | 8 |
| 03 | Data Wrangling | `groupby`, named aggregation, `transform`, pivot tables, `merge`, dates, text, method chaining | 7 |
| 04 | Data Visualization | matplotlib Figure/Axes, choosing a chart, histograms, bars, scatter, subplots, seaborn, heatmaps | 6 |
| 05 | SQL with Python | `SELECT`, `WHERE`, `GROUP BY`/`HAVING`, `CASE WHEN`, `JOIN`, CTEs, safe parameters | 7 |
| 06 | Intro to Machine Learning | train/test split, regression metrics, feature engineering, classification, overfitting | 7 |

### 3. Statistics: [`03_statistics/`](03_statistics/)

Statistical thinking, with every concept computed by hand first and then with NumPy/SciPy.

| # | Notebook | Topics | Exercises |
|---|---|---|---|
| 01 | Descriptive Statistics | data types, mean/median/mode, variance and SD, IQR, z-scores, skew | 7 |
| 02 | Probability | rules of probability, conditional probability, independence, Bayes, expected value, simulation | 7 |
| 03 | Probability Distributions | binomial, Poisson, normal, PDF/CDF/PPF, Q-Q plots, `scipy.stats` | 7 |
| 04 | Sampling and the CLT | populations vs samples, standard error, Central Limit Theorem, sampling bias | 6 |
| 05 | Confidence Intervals | t-intervals, what "95% confident" means, proportions, sample size, the bootstrap | 6 |
| 06 | Hypothesis Testing | p-values, permutation tests, t-tests, chi-square, Type I/II errors, effect size | 6 |
| 07 | Correlation and Regression | covariance, Pearson/Spearman, least squares, residuals, R², multiple regression | 7 |

### 4. SQL & Databases: [`04_sql_and_databases/`](04_sql_and_databases/)

SQL against your own PostgreSQL database (`core.pitches`: every pitch from 2016 to 2026, about 8 million rows). Each
lesson queries the database, brings the result into pandas, and analyzes or plots it.

| # | Notebook | Topics | Exercises |
|---|---|---|---|
| 01 | Connecting and Querying | connecting with `.env`, exploring the schema, fast date filters and indexes, parameters, `.sql` files | 6 |
| 02 | Aggregating in SQL | `GROUP BY`, rates with `FILTER`, the integer-division trap, `HAVING`, `CASE`, `percentile_cont`, `date_trunc` | 6 |
| 03 | CTEs, Joins and Window Functions | `WITH`, `VALUES` lookup tables, self-joins, `ROW_NUMBER`, `LAG`, running totals, fatigue curves | 6 |
| 04 | Projects: From Query to Insight | velocity trend with CIs, a paired t-test on times through the order, skill vs luck (year-to-year correlation) | 7 |

These notebooks need the database running and `.env` filled in. They only read data (`SELECT`); nothing in them changes your database.

### 5. Job-Ready Skills: [`05_job_ready_skills/`](05_job_ready_skills/)

The step from "finished a course" to "can do the job": deeper statistics, real-world data problems, professional tools,
and projects with no scaffolding. Notebooks 04 and 07 also use data that isn't baseball.

| # | Notebook | Topics | Exercises |
|---|---|---|---|
| 01 | Multiple Regression | `statsmodels`, holding variables constant, confounding and Simpson's paradox, categorical predictors, interactions, residual diagnostics, robust errors, VIF | 6 |
| 02 | Logistic Regression and Classification Metrics | odds and log-odds, odds ratios, the accuracy trap, precision/recall, thresholds, ROC/AUC, calibration | 6 |
| 03 | Experiments, Power and Multiple Testing | A/B test design, power and sample size, peeking, Bonferroni and Benjamini-Hochberg, permutation tests, the bootstrap, Bayesian A/B testing | 7 |
| 04 | Cleaning Messy Data | profiling, duplicates, inconsistent labels, money as text, mixed date formats, sentinels, missing-data reasoning, joins on bad keys, reshaping, validated pipelines | 7 |
| 05 | Git and Project Structure | commits, `.gitignore`, branches, merge conflicts, `revert`, GitHub and pull requests, `src/` and `tests/`, `requirements.txt` | 7 |
| 06 | The Machine Learning Workflow | locked test sets, baselines, pipelines, cross-validation, gradient boosting, overfitting, ridge/lasso, tuning, leakage (target, group, time), permutation importance | 7 |
| 07 | Capstone Projects | three open-ended projects with a rubric: school spending (regression), an email experiment (messy data + A/B), predicting next season (SQL + honest validation) | 3 projects |

Notebook 04 and the second capstone generate their messy data with [`messy_store.py`](05_job_ready_skills/messy_store.py).
Don't read that file until you've cleaned the data: it lists every planted problem. Notebook 05 runs real git commands
in throwaway folders in your temp directory, never in your own projects. The third capstone needs the database.

### 6. Software Engineering for Data: [`06_software_engineering/`](06_software_engineering/)

Writing analysis code that others can trust, run and maintain: the habits that separate a senior analyst from a
capable one.

| # | Notebook | Topics | Exercises |
|---|---|---|---|
| 01 | From Notebook to Module | why notebook code rots, pure functions, not changing inputs, constants, modules, packages, `src/` layout, `__main__` | 6 |
| 02 | Testing with pytest | project setup, reading failures, edge cases, `pytest.raises`, `parametrize`, fixtures, `tmp_path`, test-first bug fixes | 6 |
| 03 | Readable Code | naming, type hints, docstrings and doctests, dataclasses, guard clauses, gotchas linters catch, formatters and type checkers | 6 |
| 04 | Logging, Errors and Validation | `logging`, what (not) to log, good error messages, custom exceptions, `raise ... from`, validating DataFrames, retries | 7 |
| 05 | Command-Line Tools and Configuration | `argparse`, `main(argv) -> int`, stdout vs stderr, TOML config, settings precedence, `python -m` | 6 |
| 06 | Performance | timing and profiling, vectorisation, sets vs lists, growing DataFrames, memory and dtypes, Parquet, caching | 7 |
| 07 | Bigger Data with Parquet, DuckDB and Polars | partitioned datasets, SQL on files, Polars expressions, lazy queries, choosing a tool | 7 |
| 08 | Code Review and Refactoring | what reviewers look for, common data bugs, writing review comments, golden-master tests, **project**: refactor a legacy report | 3 + project |

In most exercises you write tests, and the check runs them against deliberately broken code: tests that don't catch
the bugs don't pass. All practice projects are created in your temp directory.

### 7. Web Development: [`07_web_development/`](07_web_development/)

How the web works, from both sides: calling APIs, building them, data apps, and then JavaScript, Node.js and
browser front-ends, ending with a full-stack project. Notebooks 01-05 are Python; 06-09 are JavaScript.

| # | Notebook | Topics | Exercises |
|---|---|---|---|
| 01 | How the Web Works | clients and servers, URLs, HTTP methods, status codes and headers, JSON, a raw HTTP exchange | 7 |
| 02 | Calling APIs | `requests`, timeouts, auth tokens kept out of code, pagination, retries and rate limits, `pd.json_normalize` | 7 |
| 03 | Building an API with FastAPI | routes and parameters, validation, Pydantic models, `HTTPException`, NumPy/NaN JSON traps, `TestClient`, uvicorn | 6 |
| 04 | Structuring a Real API | routers and an app factory, `Depends`, DuckDB, SQL injection, pagination, API keys, CORS, dependency overrides | 6 |
| 05 | Data Apps with Streamlit | the rerun model, widgets, layout, caching, session state, forms, testing with `AppTest` | 7 |
| 06 | JavaScript Fundamentals | JavaScript for Python programmers: `const`/`let`, `===`, truthiness, arrow functions, array methods and the `sort` trap, objects, `?.`/`??`, classes, modules | 8 |
| 07 | Node.js | `process.argv`, exit codes, `package.json` and npm, files, promises and `async`/`await`, `Promise.all`, `fetch`, `node:test`, `node:http` | 7 |
| 08 | JavaScript in the Browser | HTML, CSS, the DOM and events, XSS and escaping, SVG charts, testable render modules, serving a site from FastAPI, developer tools | 7 |
| 09 | Full-Stack Project | **project**: an API contract, a FastAPI backend with pytest tests, a JavaScript dashboard with `node:test` tests, run as one app | 7 steps |

Every server runs on your own computer (`127.0.0.1`) and every practice file goes in your temp directory. Notebooks
06-09 need [Node.js](https://nodejs.org) (see [`SETUP.md`](00_getting_started/SETUP.md), section 8).

### 8. Advanced Statistics: [`08_advanced_statistics/`](08_advanced_statistics/)

The methods senior analysts reach for when averages and t-tests aren't enough: counts, small groups, cause and effect,
forecasts and time-to-event data. It ends with a complete study, from messy data to a memo.

| # | Notebook | Topics | Exercises |
|---|---|---|---|
| 01 | ANOVA and Nonparametric Tests | F-tests, eta squared, Tukey's HSD, Welch's ANOVA, two-way ANOVA and interactions, rank tests, choosing a test | 6 |
| 02 | Likelihood and Generalized Linear Models | maximum likelihood, standard errors, Poisson regression, offsets and rate ratios, overdispersion, likelihood ratio tests, AIC | 6 |
| 03 | Bayesian Statistics | priors and posteriors, credible intervals, prior sensitivity, prediction, Bayesian A/B tests, MCMC and its checks | 6 |
| 04 | Hierarchical Models | clustered data, ICC, partial pooling and shrinkage, mixed models, random slopes, within vs between effects | 6 |
| 05 | Causal Inference Foundations | potential outcomes, causal diagrams, confounders, mediators and colliders, matching, weighting, placebo tests | 6 |
| 06 | Natural Experiments | difference-in-differences, event studies, regression discontinuity, instrumental variables, choosing a design | 6 |
| 07 | Time Series and Forecasting | decomposition, autocorrelation, spurious correlation, baselines, exponential smoothing, ARIMA, rolling backtests, intervals | 6 |
| 08 | Survival Analysis | censoring, Kaplan-Meier, RMST, log-rank test, Cox model, immortal time bias | 6 |
| 09 | PCA and Clustering | loadings, scaling, k-means from scratch, choosing k, Gaussian mixtures, checking that clusters are real | 6 |
| 10 | Project: A Full Statistical Study | **project**: did a reminder program work, is it worth the money, and what should the director do? | 7 steps |

Notebooks 05-08 and 10 use simulated data on purpose: the true answer is known, so you can see which methods find it.
Everything in this track also runs in the mobile version.

### 9. Machine Learning: [`09_machine_learning/`](09_machine_learning/)

What happens inside the models you used in Data Science 06 and Job-Ready 06, and everything around them: features, costs,
explanations, text, recommendations, neural networks, and keeping a model healthy after it goes live.

| # | Notebook | Topics | Exercises |
|---|---|---|---|
| 01 | Trees, Forests and Boosting | Gini and split search, overfitting, bagging, random forests, boosting from scratch, early stopping, extrapolation | 6 |
| 02 | Feature Engineering | domain features, cycles, missing-value flags, target encoding, history features without leakage, ablation | 6 |
| 03 | Rare Events and Costly Decisions | precision-recall curves, cost-based thresholds, limited capacity, class weights and resampling, calibration | 6 |
| 04 | Explaining Models | permutation importance, partial dependence and ICE, Shapley values from scratch, finding leaks, monotonic constraints | 6 |
| 05 | Working with Text | bag of words, TF-IDF, naive Bayes from scratch, error analysis, similarity search, embeddings | 6 |
| 06 | Recommender Systems | baselines, item similarity, matrix factorization, precision@k and NDCG, cold start, exposure bias | 6 |
| 07 | Neural Networks from Scratch | layers, backpropagation in NumPy, gradient checks, mini-batches, softmax, reading digits | 6 |
| 08 | Deep Learning with PyTorch | tensors, autograd, the training loop, dropout, CNNs, saving models, transfer learning | 6 |
| 09 | Deploying and Monitoring a Model | artifacts, input checks, serving, training/serving skew, drift, champion and challenger, model cards | 6 |
| 10 | Project: Churn from Start to Finish | **project**: whom should the team call, what is it worth, and is this month's data safe to use? | 7 steps |

Notebook 08 needs PyTorch, which isn't in `requirements.txt` because of its size: see [`SETUP.md`](00_getting_started/SETUP.md),
section 9. In the mobile version, notebook 08 and one cell of notebook 09 don't run.

### 10. Advanced SQL: [`10_advanced_sql/`](10_advanced_sql/)

From writing queries to designing the database behind them. It uses [DuckDB](https://duckdb.org) inside the notebook, so you can create,
change and break tables freely; your PostgreSQL database isn't touched. Notes point out where PostgreSQL differs.

| # | Notebook | Topics | Exercises |
|---|---|---|---|
| 01 | Joins and NULLs in Depth | fan-out, lost rows, three-valued logic, anti-joins, comparing tables, range and `ASOF` joins | 6 |
| 02 | Advanced Window Functions | frames, calendar-aware moving averages, ranking with ties, `QUALIFY`, shares, `ROLLUP`, pivots | 6 |
| 03 | Classic Hard Problems | latest version, streaks, sessions, overlapping periods, peaks, gaps, retention | 6 |
| 04 | Recursive Queries | calendars, org charts, branch totals, bills of materials, networks and circles | 6 |
| 05 | Designing Tables | keys, relationships, constraints, types, normal forms, views | 6 |
| 06 | Changing Data Safely | upserts, `MERGE`, transactions, concurrent changes, migrations, history | 6 |
| 07 | Making Queries Fast | indexes, query plans, sargable filters, N+1, keyset pagination, column stores | 6 |
| 08 | Data Warehouses | star schemas, grain, additive measures, slowly changing dimensions | 6 |
| 09 | Pipelines and Data Quality | raw, staging and marts, quarantine, incremental loads, late data, data tests | 6 |
| 10 | Project: Build a Small Warehouse | **project**: from messy daily files to a tested star schema that answers business questions | 7 steps |

Many exercises in notebooks 01-03 are typical interview questions. The whole track also runs in the mobile version.

### 11. Business and Product Analytics: [`11_business_analytics/`](11_business_analytics/)

What companies actually ask analysts: is it going well, why did it change, and what should we do? All notebooks analyze the same
made-up company, a plant-care app with a paid plan and a web shop. `plant_app.py` creates its data and lists the effects hidden in
it, so read that file only after the track.

| # | Notebook | Topics | Exercises |
|---|---|---|---|
| 01 | Metrics That Matter | definitions, active users, ratios, recurring revenue, metric trees, guardrails | 6 |
| 02 | Funnels and Conversion | ordered funnels, conversion windows, comparing groups, finding the best opportunity | 6 |
| 03 | Cohorts and Retention | cohort tables, retention curves, user flows, early signals | 6 |
| 04 | Customer Value | LTV, acquisition cost, margin, payback, marginal cost | 6 |
| 05 | Segmentation | RFM, testing segments, transition matrices, regression to the mean | 6 |
| 06 | Why Did the Metric Change? | a step-by-step procedure, mix and rate effects, Simpson's paradox | 6 |
| 07 | Business Forecasting | calendar effects, bias, ranges, driver models, decisions with unequal costs | 6 |
| 08 | Anomaly Detection | robust expectations, limits for rates, CUSUM, false alarms, useful alerts | 6 |
| 09 | Dashboards People Use | questions first, fair comparisons, a one-page report, freshness and trust | 6 |
| 10 | Project: Analyze a Subscription Business | **project**: from a vague question to a budget recommendation and a memo | 7 steps |

### 12. Senior Practice: [`12_senior_practice/`](12_senior_practice/)

The part of the job that isn't in the data: choosing the right question, planning, writing, explaining uncertainty,
reviewing, dealing with mistakes, ethics, people, and your own portfolio. There's less code and more judgment. Writing
exercises check only the form of your text, so compare the content with the model answers in `solutions/`.

| # | Notebook | Topics | Exercises |
|---|---|---|---|
| 01 | From Vague Request to Clear Question | the decision behind a request, value of information, definitions, mock-ups, scopes | 6 |
| 02 | Planning and Estimating Analysis Work | your own estimation record, adding up uncertain durations, riskiest first, cost of delay, status updates | 6 |
| 03 | Writing Decision Memos | the answer first, numbers in text, plain words, a text checker, cutting | 6 |
| 04 | Explaining Uncertainty to Non-Experts | natural frequencies, absolute and relative risk, reading intervals, quantile dot plots, calibration | 6 |
| 05 | Reviewing Other People's Analyses | the order of a review, quick checks, recalculating claims, the usual mistakes, writing the review | 6 |
| 06 | When Analyses Go Wrong | the first hour, corrections, blameless postmortems, layered checks, specification curves | 6 |
| 07 | Ethics, Privacy and Fairness | re-identification, k-anonymity, small cells, differential privacy, fairness measures, saying no | 6 |
| 08 | Working with Stakeholders | who's who, saying no with options, unwelcome results, pressure on numbers, analyzing your own work | 6 |
| 09 | Mentoring and Interviewing | helping and feedback, delegating, structured interviews, Cohen's kappa, interview practice | 6 |
| 10 | Portfolio Capstone | **project**: your own question, a project skeleton, leak and README checkers, a senior rubric | 7 steps |

## Suggested order

The tracks build on each other:

```
Getting Started 01-04
      →  Python 01-05  →  Data Science 01-02  →  Statistics 01-02  →  Data Science 03-04
      →  Statistics 03-05  →  Python 06-08  →  Data Science 05  →  SQL 01-03
      →  Statistics 06-07  →  SQL 04  →  Data Science 06
      →  Job-Ready 01-06  →  Job-Ready 07 (capstones)
      →  Software Engineering 01-08
      →  Web Development 01-09
      →  Advanced Statistics 01-10
      →  Machine Learning 01-10
      →  Advanced SQL 01-10
      →  Business Analytics 01-10
      →  Senior Practice 01-10
```

Job-Ready 04 (messy data) and 05 (git) only need Python and pandas, so you can do them any time after Data Science 03.
Starting git early is a good idea: commit your exercise work as you go.
Software Engineering 01-03 only need Python 01-07 and Data Science 01-03, so they also fit well right after Job-Ready 05.
Web Development needs Software Engineering 01-02 (modules and pytest) and SQL 01; notebooks 01-03 can come right after those.
Advanced Statistics needs Statistics 01-07 and Job-Ready 01-03 and 06, but not Software Engineering or Web Development, so
you can take it right after the Job-Ready track if you prefer statistics to programming.
Machine Learning needs Data Science 06 and Job-Ready 01-06. Advanced Statistics 03-05 and 09 help in places, and Web Development 03
helps with one section of notebook 09.
Advanced SQL only needs Python 01-07, Data Science 01-05 and SQL 01-03 (or, without the PostgreSQL database, just Data Science 05),
so you can take it much earlier. It's a good choice before a job interview.
Business Analytics needs Data Science 01-04, Statistics 01-07 and Job-Ready 01 and 03. Advanced Statistics 05, 07 and 08 help in
places. Machine learning and web development aren't needed.
Senior Practice 01-05 only need Statistics 01-06 and Job-Ready 01-03, and are worth reading early: the habits are easier to learn
before the bad ones set in. Notebook 10 (the capstone) is the end of the course.

## From junior to senior

This is a rough map, not a guarantee. Each level assumes the one before it, and real experience counts as much as notebooks.

| Level | You can | Notebooks |
|---|---|---|
| **Junior** | clean and analyze data with pandas and SQL, use basic statistics correctly, build a simple model, and present a result | Getting Started, Python 01-07, Data Science 01-05, Statistics 01-07, SQL 01-04, Job-Ready 01-07 |
| **Mid** | work independently on a business question, write maintainable and tested code, model data, choose metrics, judge experiments, and explain why a number changed | Python 08, Data Science 06, Software Engineering 01-08, Advanced SQL 01-10, Business Analytics 01-10, Advanced Statistics 01-07, Machine Learning 01-04, Senior Practice 01-05 |
| **Senior** | find the question behind a request, choose the right method for causal questions, survival and prediction, review others' work, handle mistakes and ethical problems, and lead people and projects | Advanced Statistics 08-10, Machine Learning 05-10, Senior Practice 06-10, plus Web Development 01-09 if you build data products |

To check yourself, do the exercises of a level **without** the lessons. If you can explain why each answer works, you're there.

If you can already use a terminal and run notebooks, skim Track 0's exercises and move on.
If you already know basic Python, skim the Python notebooks by doing their exercises first, and go back to a lesson only when you get stuck.

## How to work through a notebook

1. Open it in VS Code (or Jupyter) and choose the project's `.venv` Python as the kernel.
2. Run the cells from the top with `Shift + Enter`. **Run the lessons before the exercises**: the exercises use variables the lessons create.
3. After each example, change something and run it again. Predict the output before you run it.
4. For each exercise, write your code, run it, then run the check cell below it:
   - `Correct!` means you've got it.
   - An `AssertionError` message gives a hint about what's wrong.
5. Stuck for more than 15 minutes? Re-read the related lesson section, then look at the solution, then **close it and write it again yourself**.

### Starting an exercise over

Your answers are saved in the notebook, so to practice it again you need a fresh copy. Close the notebook, then run
this from the project folder:

```
python course/reset.py --list                  # which notebooks you have changed
python course/reset.py 01_variables_and_types  # reset one (any unique part of its name works)
python course/reset.py --all                   # reset every notebook you have changed
```

Before resetting, your version is copied to `course/my_attempts/` with the date and time in its name, so you can
always compare an old attempt with a new one. The untouched notebooks are stored in `course/originals.zip`.

## Setup

All packages are already in the project's virtual environment. To recreate it elsewhere, see
[`00_getting_started/SETUP.md`](00_getting_started/SETUP.md), or in short:

```
pip install -r course/requirements.txt
```

Job-Ready 05 also needs [git](https://git-scm.com/downloads) installed, and Web Development 06-09 need
[Node.js](https://nodejs.org). Machine Learning 08 needs PyTorch ([`SETUP.md`](00_getting_started/SETUP.md), section 9).

The data notebooks find `data/practice_data.csv` automatically by searching up from the notebook's folder, so they work
from both `course/` and `course/solutions/`.

## Keep practicing

- **Codewars** (your `code_wars/` folder): after Python 02-04 and 08, 8 kyu and 7 kyu problems are a good fit.
- **Your own questions**: the best exercise is a question you actually care about. Pick one (who throws the nastiest
  slider? does velocity drop in late innings?) and answer it with the tools from these notebooks.
- **More statistics**: `learning_resources/ISLP_website.pdf` (*An Introduction to Statistical Learning with Python*) is
  a good companion to Job-Ready 01, 02 and 06, and the natural next step after the course.
- **A portfolio**: put each capstone in its own GitHub repository with a README, then repeat the process on a dataset
  you find yourself.
