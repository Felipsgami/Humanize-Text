# Agent instructions

This repository is an agent skill for editing prose. If you are an agent working here:

- **To use the skill**, read `SKILL.md` and follow it. The language rules are in `references/blacklist-<lang>.md` (en, pt-BR, es, fr, de) and, for the provisional languages (ru, zh, he, fi, sr, th), `references/languages-provisional.md`; the workflow in `references/method.md`, the truth test in `references/status-check.md`.
- **The meter** is `scripts/scan.py` (Python 3.9+, standard library only). Run it by its path from this folder.
- **Without a skills loader**, `PROMPT.md` holds the whole method in one file.
- **To change the lexicon**, a new rule comes with its count in human speech (`scan.py --validate-lexicon <folder> --lang pt|en`) and a real example; a second-order strong rule stays under 5 per million words of speech. For Portuguese, also check written prose: `python scripts/books.py stats` on one or two contemporary books from before 2021 (only aggregates are written to the repository; never commit book text or titles). Serbian rules are written in Latin script; the meter compiles the Cyrillic form. Then run `python -m unittest discover -s tests`.
- This is an editing method. It never strips watermarks or provenance marks and never measures success by an AI detector.
