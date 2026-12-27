class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        n = len(nums)

        result = [1]*n

        pref = 1

        for i in range(n):
            result[i] = pref
            pref = pref*nums[i]

        postf = 1

        for j in range(n-1,-1,-1):
            result[j] = result[j]*postf
            postf = postf*nums[j]

        return result
        