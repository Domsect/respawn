"""Simulate replacing a database table with backup rows, entirely in memory.

Our example release supports integer schema versions 4 through 6.
Backups just outside either limit must leave the existing rows untouched.

>>> table = ["original"]
>>> restore(table, 3, ["old backup"])
Traceback (most recent call last):
    ...
ValueError: Cannot restore schema 3: expected an integer from 4 to 6
>>> table
['original']
>>> restore(table, 7, ["new backup"])
Traceback (most recent call last):
    ...
ValueError: Cannot restore schema 7: expected an integer from 4 to 6
>>> table
['original']

Both endpoints and the version between them are supported.

>>> for version in (4, 5, 6):
...     restore(table, version, [f"row from schema {version}"])
...     print(table)
['row from schema 4']
['row from schema 5']
['row from schema 6']
"""

MIN_SCHEMA = 4
MAX_SCHEMA = 6


def restore(table, schema_version, backup_rows):
    if type(schema_version) is not int or not MIN_SCHEMA <= schema_version <= MAX_SCHEMA:
        raise ValueError(
            f"Cannot restore schema {schema_version!r}: "
            f"expected an integer from {MIN_SCHEMA} to {MAX_SCHEMA}"
        )
    table[:] = backup_rows
