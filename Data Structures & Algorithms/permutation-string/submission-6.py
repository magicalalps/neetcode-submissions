class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1= len(s1)
        n2 = len(s2)

        if n1 > n2:
            return False

        ch_arr1 = [0]*26
        ch_arr2 = [0]*26
        match = 0
        i,j = 0,0
        for ch in s1:
            ch_arr1[ord(ch) - ord('a')] += 1
        
        for j in range(n1):
            ch_arr2[ord(s2[j]) - ord('a')] += 1
        
        for k in range(26):
            if ch_arr1[k] != ch_arr2[k]:
                break
            else:
                match += 1
        if match == 26:
            return True
        else:
            match = 0
        for j in range(n1,n2):
            ch_arr2[ord(s2[j]) - ord('a')] += 1
            ch_arr2[ord(s2[i]) - ord('a')] -= 1
            for k in range(26):
                if ch_arr1[k] != ch_arr2[k]:
                    break
                else:
                    match += 1
            if match == 26:
                return True
            else:
                match = 0
            i += 1
        return False
            

