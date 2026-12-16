class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = []
        dict1 = {}
        i = 0
        for item in strs:
            x = str(sorted(item))
            if x in dict1:
                ans[dict1[x]].append(item)
            else:
                dict1[x] = i
                ans.append([item])
                i += 1
        return ans