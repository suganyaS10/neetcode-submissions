class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dict = {}
        for i in nums:
          if dict.get(i) is not None:
            return True
          else:
            dict[i] = 0
        return False