# Security Integrity Monitor

I built this project as part of my cybersecurity studies. It is a small Python program that checks whether a file's content has changed.

The program uses SHA-256 to compare the current file with a saved reference called a baseline. The configuration file in this project is simulated.

## How it works

The program reads the file as bytes and calculates its SHA-256 hash.

When creating a baseline, it saves this hash in `baseline.json`. When checking the file later, it calculates a new hash and compares it with the saved one.

The integrity check does not update the baseline.

## Project files

- `main.py`: Shows the menu and runs the selected action.
- `integrity.py`: Contains the functions for calculating hashes, creating a baseline and checking file integrity.
- `baseline.json`: Stores the reference hash.
- `test_files/system_config.txt`: Contains the simulated configuration used for testing.
- `.gitignore`: Tells Git which files to ignore.
- `README.md`: Explains the project and how to use it.

## Requirements

The program requires Python 3.

It uses `hashlib`, `json` and `pathlib` from Python's standard library, so no extra packages need to be installed.

## How to run

Open a terminal in the project folder and run:

```bash
python main.py
```

The menu shows:

```text
1. Create baseline
2. Check integrity
```

### Create a baseline

Choose `1` and type `CREATE` to confirm.

The file should contain known, correct content before creating a baseline. Creating a new baseline replaces the existing one.

### Check integrity

Choose `2` to compare the current file with the saved baseline.

The program shows the file name, the algorithm, whether the files are available and the result.

## Results

| Result | Meaning |
| --- | --- |
| `BASELINE_CREATED` | The reference hash was saved. |
| `MATCH` | The file content matches the baseline. |
| `CHANGED` | The file content is different from the baseline. |
| `FILE_MISSING` | The configuration file could not be found. |
| `BASELINE_MISSING` | The baseline file or the reference for this file is missing. |
| `BASELINE_INVALID` | The baseline contains invalid JSON or an invalid hash. |
| `FILE_READ_ERROR` | The configuration file could not be read. |
| `BASELINE_READ_ERROR` | The baseline file could not be read. |
| `BASELINE_WRITE_ERROR` | The baseline could not be saved. |

## Testing

I tested the program manually and compared the output with the expected result.

| Test | Expected result | Actual result |
| --- | --- | --- |
| Check the unchanged file against its baseline | MATCH | MATCH |
| Change `logging=enabled` to `logging=disabled` | CHANGED | CHANGED |
| Restore the original content | MATCH | MATCH |
| Rename the configuration file temporarily | FILE_MISSING | FILE_MISSING |
| Rename the baseline file temporarily | BASELINE_MISSING | BASELINE_MISSING |

After testing, I restored the original file names and configuration.

These tests cover the main behaviour of the program. They do not cover every possible error, such as permission problems or an invalid baseline.

## Limitations

`CHANGED` means that the content has changed. It does not show who changed it or whether the change was harmful.

`MATCH` means that the file matches the baseline. It does not prove that the file is safe. The baseline must come from a trusted version of the file and should be protected from unwanted changes.

The program only checks the file when it is run. It does not monitor the file continuously.

It also reads the whole file into memory, so this version is mainly intended for small files.

## Git and version control

I used Git to save versions of the project during development. I created commits after completing changes and checking the results.

The project is published on GitHub as part of my portfolio.

## Use of AI

I used ChatGPT to help write and correct the code, explain error messages and suggest improvements. I also used it to help write the documentation.

I reviewed the suggestions and tested the program manually to check the results.

## What I learned

I learned how to calculate a file's SHA-256 hash and compare it with a saved baseline.

I also practised using functions, JSON, file paths and error handling. Using Git helped me save changes and keep track of different versions of the project.