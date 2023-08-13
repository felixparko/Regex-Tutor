#!/usr/bin/env python3
import argparse, sys, json
from src.regex_tutor import find_all, explain_basic

def main(argv=None):
    p = argparse.ArgumentParser(description="Practice regexes quickly")
    p.add_argument("pattern")
    p.add_argument("text", nargs="?", default=None)
    p.add_argument("--flags", default=None, help="e.g. i,m,s")
    args = p.parse_args(argv)

    flag_map = {"i": __import__("re").I, "m": __import__("re").M, "s": __import__("re").S}
    flags = 0
    for ch in args.flags:
        flags |= flag_map.get(ch, 0)

    res = find_all(args.pattern, (sys.stdin.read() if args.text is None else args.text), flags)
    out = {"matches": res.matches, "explain": explain_basic(args.pattern)}
    print(json.dumps(out, ensure_ascii=False, sort_keys=True))

if __name__ == "__main__":
    main()
