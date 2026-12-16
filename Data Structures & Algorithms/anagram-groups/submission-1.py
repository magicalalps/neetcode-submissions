class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = []
        dict1 = {}
        i = 0
        for item in strs:
            alpha = [0]*26
            for x in item:
                alpha[ord(x)-ord('a')] += 1
            y = str(alpha)
            if y in dict1:
                ans[dict1[y]].append(item)
            else:
                dict1[y] = i
                ans.append([item])
                i += 1
        return ans