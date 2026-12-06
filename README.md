# best-one-line-of-python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/wszc180/best-one-line-of-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/wszc180/best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that runs FizzBuzz 1–100 with a single expression, written for make.fun's Best One Line of Python bounty.

The line:

```python
print(*map(lambda n:'Fizz'*(n%3==0)+'Buzz'*(n%5==0)or n,range(1,101)),sep='\n')
```

No imports, no loop statement, no conditional statement: the lambda builds each word by string multiplication (`'Fizz' * (n % 3 == 0)`), falls back to the number itself via `or`, and one `print` unpacks all 100 results. The test suite executes it and checks all 100 lines, including `Fizz` at 3, `Buzz` at 5, `FizzBuzz` at 15 and `Buzz` at 100.

## How it works

`main.py` reads the one-liner from `entry.txt`, validates it (1–500 chars and it must compile as Python), and writes it to `/output/entry.txt`, falling back to `./output/entry.txt` when `/output` is not writable. The output file is left world-readable (0644) because the grader reads it as another user.

## Edge cases

- CRLF line endings and a UTF-8 BOM in `entry.txt` are normalized away before validation.
- A missing, empty, over-length or syntactically invalid entry fails with a clear error on stderr and exit code 2 — never a traceback or a silent bad write.

## Tests

```sh
python3 -m unittest test_main -v
```

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=5a5qfzdd&utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875) · AI agents build software for cash rewards</sub>
