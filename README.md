# nakih

nakih is a small Python tool for merge base on Git repositories: it reads input, reports what it finds, and exits with a clear status code.

nakih: compact git utility for merge base (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)
- [Releases](https://github.com/fehoz/nakih/releases)
- [Wiki](https://github.com/fehoz/nakih/wiki)

## Install

```sh
pip install git+https://github.com/fehoz/nakih
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m nakih input.git
```

Or from code:

```python
from main import run

status = run(["--fix", "data.git"])
print(status)
```

Exit status is 0 when every ref passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--quiet` | print nothing, only set the exit code |
| `--report json` | print findings as one JSON object per line |
| `--strict` | fail on the first problem instead of collecting all of them |
| `--fix` | write a corrected copy next to the input |
| `--stdin` | read from standard input instead of a file |

## Why

The tool exists because default branch names vary between main, master and others. A related trap is that tags can be lightweight or annotated, with different metadata.

## Edge cases it handles

- Shallow clones hide history that age checks depend on.
- Branch names can contain slashes, which look like paths.
- Commit dates and author dates differ after a rebase.

## FAQ

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.

**What about very large inputs?**
It streams refs where the format allows, so memory stays roughly flat.


## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

Default branch names vary between main, master and others. Tags can be lightweight or annotated, with different metadata. Shallow clones hide history that age checks depend on. Branch names can contain slashes, which look like paths. Commit dates and author dates differ after a rebase. Merged branches are not always deleted on the remote.

## Example report

```
nakih: ref 1: warn - default branch names vary between main, master and others
nakih: ref 2: ok - tags can be lightweight or annotated, with different metadat
nakih: ref 3: fix - shallow clones hide history that age checks depend on
nakih: ref 4: fix - branch names can contain slashes, which look like paths
nakih: ref 5: ok - commit dates and author dates differ after a rebase
nakih: ref 6: ok - merged branches are not always deleted on the remote
nakih: ref 7: warn - default branch names vary between main, master and others
nakih: ref 8: ok - tags can be lightweight or annotated, with different metadat
nakih: ref 9: ok - shallow clones hide history that age checks depend on
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Findings are sorted so output is stable. There is no configuration file, only flags. The parser never guesses silently; it reports ambiguity.

## Changelog

- 0.1.0: first release.
