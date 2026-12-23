# Week 13: Batch processing

## What this folder contains

### Guided Scripts
- [x] `paths_demo.py`: Lists the CSV files in a folder with their stem and suffix, and creates an output folder with pathlib.
- [x] `batch_convert.py`: Converts every facility CSV in a folder into a GeoPackage of points, with logging and a summary table. It includes the Egbeda fix (renaming the lat, lon and facility columns).
- [x] `batch_summary.csv` and `batch_run.log`: Output of the guided run (6 files, Egbeda included).

### Independent Challenge (my own data: Benin City)
- [x] `make_lga_csvs.py`: Splits my 38 waste points into one CSV per LGA (Oredo 34, Egor 4).
- [x] `my_batch.py`: Converts each LGA's waste point CSV into a GeoPackage, checks the coordinates and logs each run.
- [x] `my_batch_summary.csv` and `my_batch_run.log`: Output of my run, including two deliberate failures.

## How to run it
From the repository root: `uv run month-03/week-13/my_batch.py`

## What I found
- The guided run processed six facility files in one go, and the Egbeda file converted once the rename line was in.
- My batch converted my LGA waste point files in one run and logged one line per file.
- A bad file does not stop the batch: it is logged as an ERROR and the other files carry on.
- A second run skips files whose output already exists, because OVERWRITE is False.

## What broke and what the log said
- `paths_demo.py` crashed with `NameError: name 'path' is not defined`. I had typed `path(...)` instead of `Path(...)`. I also wrote `data/processes` instead of `data/processed`, which would have created a wrong folder without any error.
- `batch_convert.py` crashed with `AttributeError: module 'logging' has no attribute 'streamHandler'`. The name is `StreamHandler`.
- The next runs printed nothing at all. The last line was `if __name__ == "_main_"` with single underscores, so `main()` never ran. It must be `"__main__"`.
- A typo, `"logitude"`, would have made every CSV fail with "missing columns", even a good one, and `glob("*csv")` should be `glob("*.csv")`.
- My two deliberate failures. The log said:

```
2026-12-20 21:56:04,181 ERROR failed on bad_columns.csv: missing columns: ['latitude', 'longitude']
2026-12-20 21:56:04,722 ERROR failed on point_outside_edo.csv: 1 point(s) outside the Edo State box: check for swapped coordinates or a wrong location
```

  The summary marks both files as `failed` and the good files as `done`.