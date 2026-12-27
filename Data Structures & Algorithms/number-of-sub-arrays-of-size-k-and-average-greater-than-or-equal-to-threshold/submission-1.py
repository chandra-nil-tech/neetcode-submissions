class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:

        
        currSum = sum(arr[:k])
        count = 0

        for L in range(len(arr) - k + 1):

            R = L + k

            if currSum / k >= threshold:
                count = count + 1
            
            if R < len(arr):
                currSum = currSum - arr[L] + arr[R] 
                

        return count
        