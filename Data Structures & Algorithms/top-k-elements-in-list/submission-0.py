class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_hash = {}

        for num in nums:
            count_hash[num] = count_hash.get(num, 0) + 1
        
        sorted_hash = sorted(count_hash, key=count_hash.get, reverse=True)
        return sorted_hash[:k]

        