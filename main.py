"""Write the one-line excuse entry for the make.fun bounty.

The competition gate reads UTF-8 text (1 to 300 characters) from
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output/entry.txt`` by default).
"""

import os

ENTRY = (
    "I only wanted 'Hello, World!', but my validator rejected the print "
    "47 times for missing locale, retries, and audit logs, so I wrote "
    "hello.yaml: 399 lines of serious safeguards and a rollback plan to "
    "earn permission, plus line 400, enable_hello: false, because "
    "production was never in the ticket."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(output_path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
