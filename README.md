# dfir-nginx-rare-pairs

Find method and path combinations observed exactly once.

## Run offline

Use Python 3.10+ with the standard library.

```sh
python3 tool.py sample.log
python3 tool.py - < sample.log
python3 -m unittest
```

## Input

Nginx access log. Use standard combined or common access lines with a method, request target and HTTP version. Path includes the query string.

Field order for tuples is ⟨client⟩, ⟨method⟩, ⟨path⟩, ⟨status⟩.
The sample uses synthetic values to exercise grouping. Use a local working copy of the log.
Input order is preserved. Sort chronologically before interpreting sequence results.
The second half receives any odd extra record.

## Output

The JSON report includes accepted and invalid counts, missing field totals and a result.
Missing means absent, null, empty string or a single dash. Blank lines are skipped.
Records with no mapped values count as invalid. Missing totals include these mapped records.
An invalid line produces exit status 1 with a partial report. File errors return 2.
The sample result is

```json
[["z", "foo"]]
```

The full input is held in memory. Results may contain sensitive log values.
Keep reports private and validate findings against the original evidence.
