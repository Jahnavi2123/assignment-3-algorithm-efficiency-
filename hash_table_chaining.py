import random


class HashTable:

    def __init__(self, capacity=11):

        self.capacity = capacity
        self.size = 0

        self.table = [[] for _ in range(capacity)]

        self.prime = 1000000007
        self.a = random.randint(1, self.prime - 1)
        self.b = random.randint(0, self.prime - 1)

    def _hash(self, key):

        return (
            (self.a * key + self.b)
            % self.prime
        ) % self.capacity

    def load_factor(self):

        return self.size / self.capacity

    def insert(self, key, value):

        if (self.size + 1) / self.capacity > 0.75:
            self._resize(
                self.capacity * 2 + 1
            )

        index = self._hash(key)

        bucket = self.table[index]

        for i, (k, v) in enumerate(bucket):

            if k == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))
        self.size += 1

    def search(self, key):

        index = self._hash(key)

        for k, v in self.table[index]:

            if k == key:
                return v

        return None

    def delete(self, key):

        index = self._hash(key)

        bucket = self.table[index]

        for i, (k, v) in enumerate(bucket):

            if k == key:
                del bucket[i]
                self.size -= 1
                return True

        return False

    def _resize(self, new_capacity):

        old_items = []

        for bucket in self.table:
            old_items.extend(bucket)

        self.capacity = new_capacity
        self.size = 0

        self.table = [
            [] for _ in range(new_capacity)
        ]

        for key, value in old_items:
            self.insert(key, value)


if __name__ == "__main__":

    ht = HashTable()

    ht.insert(1, "Apple")
    ht.insert(2, "Banana")
    ht.insert(3, "Orange")

    print(ht.search(2))

    ht.delete(2)

    print(ht.search(2))