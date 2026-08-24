class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        i = 0
        output = []
        while i < len(nums):
            for j in range((len(nums) - 1)):
                if i == j:
                    continue
                if nums[i] + nums[j] == target:
                    if i < j:
                        output.append(i)
                        output.append(j)
                    else:
                        output.append(j)
                        output.append(i)
                    break
            if len(output) > 0:
                print(output)
                return output 
                break
            else:
                i = i+1