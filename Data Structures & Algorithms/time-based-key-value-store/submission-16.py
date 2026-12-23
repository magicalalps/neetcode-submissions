class TimeMap:

    def __init__(self):
        self.keystore = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.keystore:
            self.keystore[key] = {}
        self.keystore[key][timestamp] = value
        # print(f"key:{key}, value: {self.keystore[key]}")

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.keystore:
            # print(f"{key} not found in keystore")
            return ""
        # else:
        #     print(f"{key} found in keystore")
        values = list(self.keystore[key].keys())
        # print(f"list of values of {key} is {values}")

        l, r = 0 , len(values)-1
        ans = ""
        while l <= r:
            mid = l + (r-l)// 2
            if timestamp >= values[mid]:
                ans = self.keystore[key][values[mid]]
                l = mid + 1
            else:
                r = mid - 1
        return ans
