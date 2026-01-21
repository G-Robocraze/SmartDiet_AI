# SmartDiet_AI — Diet Assistant System (ML)

Short description
-----------------

SmartDiet_AI is a small, local machine-learning powered diet assistant that analyzes dietary and grocery datasets, trains simple predictive models, and produces diet suggestions. The codebase is organized around a lightweight `libs/` package with modules for data preparation, training, prediction, and suggestion generation.

Repository layout
-----------------

Top-level files and directories you'll commonly use:

- `main.py` — (entry / example runner) simple top-level script to interact with the system.
- `feature_engineered_data.csv`, `grocery_data.csv` — example data files used by the project.
- `libs/` — core python modules:
  - `cost_estimator.py` — helper routines for cost calculations
  - `data_analysis.py` — EDA / analysis utilities
  - `diet_check.py` — routines to verify diet constraints
  - `diet_suggestion.py` — suggestion-generation logic
  - `feature_engineer.py` — feature engineering pipeline
  - `predict_next_day.py` — prediction utilities / runner
  - `train_data.py` — data splitting & preprocessing helpers
  - `training.py` — model training entry points

Quick goals of this README
-------------------------

1. Get the project running locally.
2. Show how to train models and produce predictions/suggestions.
3. Give pointers for development and contribution.

Prerequisites
-------------

- Python 3.8+ installed (use the version your environment/workflow requires).
- Git (optional — for cloning and version control).
- Recommended packages: pandas, numpy, scikit-learn, joblib (for model persistence), matplotlib/seaborn (optional for plots).

Create a virtual environment (Windows / PowerShell)
------------------------------------------------

Run these commands from the repository root in PowerShell (adjust Python executable if necessary):

```powershell
python -m venv .venv
.\ .venv\Scripts\Activate.ps1
pip install --upgrade pip
```

Install dependencies
--------------------

If you have a `requirements.txt`, install with:

```powershell
pip install -r requirements.txt
```

If `requirements.txt` is not present, a quick install of likely dependencies:

```powershell
pip install pandas numpy scikit-learn joblib
# optional: pip install matplotlib seaborn jupyter
```

Running the project (examples)
------------------------------

There are multiple entry points under `libs/` and a top-level `main.py`. The exact command may depend on the script's CLI design; below are useful examples that work for typical setups:

# 1) Quick run of the top-level script
```powershell
python .\main.py
```

# 2) Train a model (example)
```powershell
python -m libs.training
# or if training.py is a script-style runner:
python .\libs\training.py
```

# 3) Run prediction / next-day forecast (example)
```powershell
python -m libs.predict_next_day --input feature_engineered_data.csv
```

# 4) Generate diet suggestions (example)
```powershell
python -m libs.diet_suggestion --data feature_engineered_data.csv
```

Notes:
- If a module doesn't accept CLI args, open the file and call the functions from an interactive session (e.g. `python` REPL or small wrapper script). The `libs/` modules are small and meant to be reusable as imported modules.

Suggested `requirements.txt` (starter)
-------------------------------------

If you want to create a `requirements.txt`, add the following as a starting point:

```
pandas
numpy
scikit-learn
joblib
matplotlib
seaborn
```

Development
-----------

- Format code with your preferred formatter (black/flake8/etc.).
- Add unit tests for core functions under `libs/` (there are no tests by default).
- If you add heavy artifacts (models, datasets), consider adding them to `.gitignore` (or use a `models/` directory and keep large files out of the repository).

Contributing
------------

1. Fork and clone the repository.
2. Create a feature branch: `git checkout -b feat/your-feature`.
3. Add tests for new behavior.
4. Open a pull request describing the change.

Contact / License
-----------------

Add your preferred license and contact information here. If you want, I can add an `MIT` or `Apache-2.0` license file.

Troubleshooting
---------------

- If you see import errors, ensure `.` (project root) is on your PYTHONPATH or run scripts with `python -m libs.module` form.
- For Windows PowerShell activation problems, run PowerShell as Administrator or set the execution policy appropriately: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` (only if you understand the implications).

Next steps I can help with
-------------------------

- Generate a `requirements.txt` by scanning imports or running `pip freeze` from a prepared environment.
- Add a minimal CLI wrapper for `training.py` and `predict_next_day.py` so they accept standard args.
- Add a license and a CONTRIBUTING.md.

---

If you'd like, tell me which scripts you run most and I'll make exact example commands and small wrapper scripts to streamline running/training.
