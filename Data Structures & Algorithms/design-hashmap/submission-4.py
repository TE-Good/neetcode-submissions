class ListNode:
    def __init__(self, key=-1, val=-1, next=None):
        self.key = key
        self.val = val
        self.next = next


class MyHashMap:
    def __init__(self):
        self.map = [ListNode() for _ in range(1000)]

    def _get_prev(self, key):
        curr = self.map[key % len(self.map)]
        while curr.next and curr.next.key != key:
            curr = curr.next
        return curr

    def put(self, key: int, value: int) -> None:
        prev = self._get_prev(key)
        if prev.next:
            prev.next.val = value
        else:
            prev.next = ListNode(key, value)

    def get(self, key: int) -> int:
        curr = self._get_prev(key).next
        return curr.val if curr else -1

    def remove(self, key: int) -> None:
        prev = self._get_prev(key)
        if prev.next:
            prev.next = prev.next.next


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)
