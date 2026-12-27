class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        l = 0
        r = 0
        

        charCount = {}
        maxLength = 0


        while r < len(s):
            
            
            charCount[s[r]] = charCount.get(s[r], 0) + 1

            windowSize = r - l + 1

            maxFrequency = max(charCount.values())
                
            while (r - l + 1) - max(charCount.values()) > k:
                charCount[s[l]] -= 1
                l += 1

            maxLength = max(maxLength, r - l + 1)
            r += 1
        return maxLength

            
            


            