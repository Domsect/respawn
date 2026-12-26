"""Exercise a recovery freeze on an in-memory note store.

>>> notes = NoteStore()
>>> notes.put("first", "restored")
>>> notes.read_all()
{'first': 'restored'}
>>> notes.freeze()
>>> notes.read_all()
{'first': 'restored'}
>>> notes.put("second", "new")
Traceback (most recent call last):
    ...
PermissionError: recovery freeze
>>> notes.read_all()
{'first': 'restored'}
>>> notes.put("first", "changed")
Traceback (most recent call last):
    ...
PermissionError: recovery freeze
>>> notes.read_all()
{'first': 'restored'}
>>> notes.delete("first")
Traceback (most recent call last):
    ...
PermissionError: recovery freeze
>>> notes.read_all()
{'first': 'restored'}
"""


class NoteStore:
    def __init__(self):
        self._notes = {}
        self._frozen = False

    def read_all(self):
        return self._notes.copy()

    def freeze(self):
        self._frozen = True

    def _require_writable(self):
        if self._frozen:
            raise PermissionError("recovery freeze")

    def put(self, key: str, text: str):
        self._require_writable()
        self._notes[key] = text

    def delete(self, key: str):
        self._require_writable()
        del self._notes[key]
