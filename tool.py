"""nginx | Find method and path combinations observed exactly once"""
import argparse
import json
import sys
from collections import Counter, defaultdict
from itertools import groupby

FIELDS = ['client', 'method', 'path', 'status']



def parse(line):
    import re
    match = re.fullmatch(r'(\S+) \S+ \S+ \[[^\]]+\] "(\S+) (\S+) HTTP/[\d.]+" (\d{3}) \S+(?: .*)?', line.strip())
    if not match:
        raise ValueError
    return tuple(None if v == "-" else v for v in match.groups())


def analyze(rows):
    pairs = Counter((b,c) for a,b,c,d in rows if None not in (b,c))
    return [pair for pair,n in pairs.items() if n == 1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="UTF-8 Nginx access log file or - for stdin")
    args = parser.parse_args()
    rows = []
    invalid = 0
    missing = Counter()
    try:
        stream = sys.stdin if args.file == "-" else open(args.file, encoding="utf-8-sig")
        with stream:
            for line in stream:
                if not line.strip():
                    continue
                try:
                    row = parse(line)
                except (ValueError, RecursionError):
                    invalid += 1
                    continue
                missing.update(k for k, v in zip(FIELDS, row) if v is None)
                if all(v is None for v in row):
                    invalid += 1
                    continue
                rows.append(row)
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    print(json.dumps(dict(accepted=len(rows), invalid=invalid,
                          missing=missing, result=analyze(rows)), indent=2))
    return 1 if invalid else 0


if __name__ == "__main__":
    sys.exit(main())
