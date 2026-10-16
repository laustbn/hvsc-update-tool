#!/usr/bin/env python3
from __future__ import annotations

import os
import os.path
from base64 import b64decode
from pathlib import Path

# DEMOS/Commodore/C_Prog_Ref_Guide_example_10_BASIC.sid
sidtune = b64decode(
    "UlNJRAACAHwAAAAAAAAAAQABAAAAAEM9IFByb2cgUmVmIEd1aWRlIChleGFtcGxlIDEwKQAAPD8+AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAxOTgyIENvbW1vZG9yZQAAAAAAAAAAAAAAAAAAAAAAAAAeAAAAAAEIDQgKAFOyNTQyNzIAIggUAIFMsjCkMjQ6l1OqTCwwOoIALwgeAJdTqjEsMTMwADoIKACXU6o1LDkARwgyAJdTqjE1LDMwAFQIPACXU6oyNCwxNQBoCEYAgUyyMaQxMjqXU6o0LDIxAIAIUACBVLIxpDEwMDA6gjqXU6o0LDIwAJIIWgCBVLIxpDEwMDA6gjqCAAAA"
)


def setup_mock_hvsc(next_version, commands):
    """Setup a mock HVSC"""
    Path("C64Music/DOCUMENTS").mkdir(parents=True, exist_ok=True)
    Path("C64Music/MUSICIANS/H/Hubbard_Rob").mkdir(parents=True, exist_ok=True)

    # HVSC.txt with the current version
    hvsids = """-----------------------------------------------------------------------------
                        T H E   H I G H   V O L T A G E
                          S I D   C O L L E C T I O N

                                  Release 84
"""
    with open("C64Music/DOCUMENTS/HVSC.txt", "w", newline="\r\n") as f:
        f.write(hvsids)

    with open("C64Music/DOCUMENTS/Update84.hvs", "w", newline="\r\n") as f:
        f.write(preamble(84))

    with open("C64Music/MUSICIANS/H/Hubbard_Rob/Test.sid", "wb") as f:
        f.write(sidtune)

    write_update(commands)
    return next_version


def preamble(version):
    return f"""# High Voltage SID Collection: Update #{version}
# Date: December 25, 2025
#
# Resulting Version: {version}
#  Previous Version: {version - 1}
#
"""


def write_update(commands, next_version=85):
    """Write the script we're going to test"""
    Path("C64Music/update").mkdir(parents=True, exist_ok=True)
    update = preamble(next_version)

    with open(f"C64Music/update/Update{next_version}.hvs", "w", newline="\r\n") as f:
        f.write(update)
        f.write(commands)

    # Paths are conventions, so not really important
    Path("C64Music/update/new/MUSICIANS/H/Hubbard_Rob").mkdir(
        parents=True, exist_ok=True
    )
    with open("C64Music/update/new/MUSICIANS/H/Hubbard_Rob/Test.sid", "wb") as f:
        f.write(sidtune)


test_cases = {
    "destination exists (move)": lambda: setup_mock_hvsc(
        85,
        f"""#
MOVE
/update/new/MUSICIANS/H/Hubbard_Rob/
/MUSICIANS/H/Hubbard_Rob/
""",
    ),
    "destination is not directory (move)": lambda: setup_mock_hvsc(
        85,
        f"""#
MOVE
/update/new/MUSICIANS/H/Hubbard_Rob/
/MUSICIANS/H/Hubbard_Rob/Test.sid
""",
    ),
    "destination error (move)": lambda: setup_mock_hvsc(
        85,
        f"""#
MOVE
/update/new/MUSICIANS/H/Hubbard_Rob/Test.sid
/MUSICIANS/H/Hubbard_Rob/unpublished/Test.sid
""",
    ),
    "source doesn't exist (move)": lambda: setup_mock_hvsc(
        85,
        f"""#
MOVE
/update/new/MUSICIANS/H/Hubbard_Ron/
/MUSICIANS/H/Hubbard_Rob/
""",
    ),
    "no-mode": lambda: setup_mock_hvsc(
        85,
        f"""#
/update/new/MUSICIANS/H/Hubbard_Rob/
""",
    ),
    "file does not exit (title)": lambda: setup_mock_hvsc(
        85,
        f"""#
TITLE
/MUSICIANS/H/Hubbard_Rob/DoesNotExist.sid
Foo
""",
    ),
    # Various premature end of script
    "premature end of script (move)": lambda: setup_mock_hvsc(
        85,
        f"""#
MOVE
/update/new/MUSICIANS/H/Hubbard_Rob/
""",
    ),
    "premature end of script (credits)": lambda: setup_mock_hvsc(
        85,
        f"""#
CREDITS
/update/new/MUSICIANS/H/Hubbard_Rob/Bad.sid
""",
    ),
    "delete non-existing": lambda: setup_mock_hvsc(
        85,
        f"""#
DELETE
/update/new/MUSICIANS/H/Hubbard_Ron
""",
    ),
    "delete non-empty": lambda: setup_mock_hvsc(
        85,
        f"""#
DELETE
/update/new/MUSICIANS/H
""",
    ),
}
