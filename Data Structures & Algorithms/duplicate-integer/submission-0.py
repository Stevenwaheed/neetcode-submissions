class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duplicates = {}
        for num in nums:
            duplicates[num] = duplicates.get(num, 0)  + 1

        for duplicate in duplicates.values():
            if duplicate > 1:
                return True
        
        return False