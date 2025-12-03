
class AllOne:

    def __init__(self):
        """
        Initialize your data structure here.
        """
        self.db = {}

    def inc(self, key: str) -> None:
        """
        Inserts a new key <Key> with value 1. Or increments an existing key by 1.
        """
        if key in self.db.keys():
            self.db[key] += 1
        else:
            self.db[key] = 1

    def dec(self, key: str) -> None:
        """
        Decrements an existing key by 1. If Key's value is 1, remove it from the data structure.
        """
        if not self.db:
            return
        elif self.db[key] > 1:
            if key in self.db.keys():
                self.db[key] -= 1
        else:
            del self.db[key]
    
    def getMaxKey(self) -> str:
        """
        Returns one of the keys with maximal value.
        """
        return max(self.db, key=self.db.get) if self.db else ""

    def getMinKey(self) -> str:
        """
        Returns one of the keys with Minimal value.
        """
        return min(self.db, key=self.db.get) if self.db else ""


# Your AllOne object will be instantiated and called as such:
# obj = AllOne()
# obj.inc(key)
# obj.dec(key)
# param_3 = obj.getMaxKey()
# param_4 = obj.getMinKey()
