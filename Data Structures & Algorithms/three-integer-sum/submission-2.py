class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        i = 0
        triplets = []
        for i in range(len(nums) - 2):
            j = i + 1
            k = len(nums) - 1

            while j < k:
                sub_total = nums[i] + nums[j] + nums[k]
                if sub_total == 0:
                    triplets.append(tuple([nums[i], nums[j], nums[k]]))
                    j +=1
                    k -= 1
                elif sub_total > 0:
                    k -= 1
                elif sub_total < 0:
                    j += 1

        return list(set(triplets))            








        