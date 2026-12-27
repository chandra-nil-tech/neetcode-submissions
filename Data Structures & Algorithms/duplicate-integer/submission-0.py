class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duplicate_dict = {}
        for number in nums:
            if duplicate_dict.get(number):
                return True
            else:
                duplicate_dict[number] = 1
        return False

        