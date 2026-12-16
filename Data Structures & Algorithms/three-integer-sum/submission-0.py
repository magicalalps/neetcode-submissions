class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = {}
        print(nums)
        for i in range(len(nums)-2):
            a,b = i+1, len(nums)-1
            while(a<b):
                if nums[a]+nums[b]+nums[i] ==0:
                    print(i,a,b)
                    ans[(nums[i],nums[a],nums[b])] = True
                    a+=1
                    b-=1
                elif nums[a]+nums[b]+nums[i] <0:
                    a+=1
                else:
                    b-=1
        
        return [list(key) for key in ans.keys()]
                
        