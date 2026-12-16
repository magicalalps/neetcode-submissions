class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = count.get(num,0)+1
        arr = []
        for key,value in count.items():
            arr.append([key, value])
        arr.sort(reverse = True, key = lambda x : x[1])
        res = []
        i = 0
        while i < k:
            res.append(arr[i][0])
            i += 1
        return res
        