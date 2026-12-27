class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duplicate_set = set()
        for number in nums:
            if number in duplicate_set:
                return True
            duplicate_set.add(number)

        return False

        