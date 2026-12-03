class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        temp = [0] * 2
        for i, j in enumerate(nums):
            for i1, j1 in enumerate(nums):
                if j + j1 == target:
                    temp[0] = i1
                    temp[1] = i
                    break
        return temp


        