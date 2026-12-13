# Local grader-style check

Method: copied the entry to a temp folder, made files read-only (0444) and
folders read-only (0555), then ran `main.py` as user `nobody` from cwd `/`
twice, both times with `MAKEFUN_OUTPUT_DIR` pointing at the same writable
temp output folder.

Results:

- Run 1 exit code: 0
- Run 2 exit code: 0
- `entry.txt` byte-identical across both runs: yes (`cmp` clean)
- SHA-256 of `entry.txt` (both runs):
  `11daab36b2bd5b5ece91db63fad1b4fc5352ebeae441e75a1282f0a86a0182ba`
- `entry.txt` mode: 644, size: 98 bytes (97-character line plus trailing LF)
- Line: 97 characters, 17 words (gate: 1-180 chars; judge cap: 25 words)
- Temp test folder removed after the check.
