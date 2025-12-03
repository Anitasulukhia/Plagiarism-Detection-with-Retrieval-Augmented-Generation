class AllOne:

    def __init__(self):
        """
        Constructor for AllOne object. Uses internal dictionary to store key-value pairs.
        """
        self._store = dict()

    def inc(self, key: str) -> None:
        """
        Insert the key with a value of 1, or increase existing key's value by 1.
        """
        if key in self._store:
            self._store[key] += 1
        else:
            self._store[key] = 1

    def dec(self, key: str) -> None:
        """
        Decrease value of key by 1. Remove key if its value drops to 0.
        """
        if not self._store:
            return
        if key in self._store:
            if self._store[key] > 1:
                self._store[key] -= 1
            else:
                self._store.pop(key)
        # No action if key doesn't exist

    def getMaxKey(self) -> str:
        """
        Retrieve one key with the highest value, or empty string if the store is empty.
        """
        return max(self._store, key=self._store.get, default="") if self._store else ""

    def getMinKey(self) -> str:
        """
        Retrieve one key with the minimum value, or empty string if the store is empty.
        """
        return min(self._store, key=self._store.get, default="") if self._store else ""

# Example usage for testing (uncomment to use):
# o = AllOne()
# o.inc("a")
# o.inc("a")
# o.inc("b")
# o.dec("a")
# print(o.getMaxKey()) # Output may be "a" or "b"
# print(o.getMinKey()) # Output may be "b"