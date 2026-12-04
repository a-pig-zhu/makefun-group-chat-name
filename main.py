#!/usr/bin/env python3
"""Entry for make.fun bounty 'Name the Group Chat Between You and the Judge AI'. Prints the entry verbatim."""

ENTRY = "Appeal Denied (And So Is My Prompt)"


def main() -> None:
    # flush so the line is emitted even when stdout is piped.
    print(ENTRY, flush=True)


if __name__ == "__main__":
    main()
