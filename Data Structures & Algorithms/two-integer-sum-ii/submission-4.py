class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i, j = 0 , len(numbers)-1
        while i < j:
            data = numbers[i] + numbers[j]
            if data == target:
                return [i + 1, j + 1]
            elif data < target:
                i += 1
            else:
                j -= 1
        return [-1, -1]
