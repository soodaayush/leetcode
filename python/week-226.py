# https://leetcode.com/problems/time-based-key-value-store/

# Design a time-based key-value data structure that can store multiple values
# for the same key at different time stamps and retrieve the key's value at a
# certain timestamp.

# Implement the TimeMap class:
# TimeMap() Initializes the object of the data structure.
# void set(String key, String value, int timestamp) Stores the key key with
# the value value at the given time timestamp.

class TimeMap:

    def __init__(self):
        self.dic = {}

    # Time Complexity: O(1)
    # Space Complexity: O(n)
    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.dic:
            self.dic[key] = []
        self.dic[key].append((value, timestamp))

    # Time Complexity: O(log n)
    # Space Complexity: O(n)
    def get(self, key: str, timestamp: int) -> str:
        if key not in self.dic:
            return ""

        arr = self.dic[key]
        left = 0
        right = len(arr) - 1
        res = ""

        while left <= right:
            mid = left + (right - left) // 2

            if arr[mid][1] <= timestamp:
                res = arr[mid][0]
                left = mid + 1
            else:
                right = mid - 1

        return res


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)