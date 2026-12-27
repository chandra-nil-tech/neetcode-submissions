class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:

        
        currSum = sum(arr[:k])
        count = 0

        print(currSum)


        for L in range(len(arr) - k + 1):

            if currSum / k >= threshold:
                count += 1
            
            print(L, L + k, currSum)

            if L + k + 1 < len(arr):

                currSum = currSum - arr[L] + arr[L + k]

        return count
        



