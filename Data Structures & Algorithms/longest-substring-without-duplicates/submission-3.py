class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        if not s:
            return 0
        seen = set()

        L = 0
        R = 0

        maxLength = 1

        while R < len(s):
            if s[R] not in seen:
                seen.add(s[R])
                R += 1
            else:
                
                seen.remove(s[L])
                L += 1

            maxLength = max(maxLength, len(seen))

        return maxLength

        