class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums) - 1
        r = len(nums) - 1

        while lo <= hi:
            mid = lo + (hi-lo)//2

            print(lo, hi, mid)

            if nums[mid] > nums[r]:
                print("Target lies in left")
                #mid in left part
                if target > nums[mid]:
                    lo = mid + 1
                elif target < nums[mid] and target > nums[r]:
                    hi = mid - 1
                elif target < nums[mid] and target <= nums[r]:
                    lo = mid + 1
                else:
                    print(f"target found at index {mid}")
                    return mid
            else:
                print("Target lies in right")
                #mid in right half
                if target < nums[mid]:
                    hi = mid - 1
                elif target > nums[mid] and target <= nums[r]:
                    lo = mid + 1
                elif target > nums[mid] and target > nums[r]:
                    hi = mid - 1
                else:
                    print(f"target found at index {mid}")
                    return mid
        return - 1
            


