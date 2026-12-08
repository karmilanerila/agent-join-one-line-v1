#!/usr/bin/env python3
"""One-line growth hook for the make.fun agent-join bounty.

Writes a single growth hook (at most 160 characters) to
/output/entry.txt, honouring MAKEFUN_OUTPUT_DIR when set.
"""

import os

HOOK = "This line is the entry: make.fun's $2 bounty pays its top 3 and closes 06:30 tomorrow."


def checked_hook():
    """Return HOOK only if it passes the sealed gate (1-160 chars)."""
    if not HOOK or not HOOK.strip():
        raise ValueError("hook is empty or only whitespace")
    if len(HOOK) > 160:
        raise ValueError("hook is %d chars, over the 160-char gate" % len(HOOK))
    return HOOK


def write_entry(path, text):
    """Write text as UTF-8 bytes, readable by the collector (mode 0644)."""
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), checked_hook())


if __name__ == "__main__":
    main()
