class Solution:
    def heapifyd(self,nums,n,ind):
        largest = ind
        left = 2*ind+1
        right = 2*ind+2

        if left < n and nums[left] > nums[largest]:
            largest = left
        if right < n and nums[right] > nums[largest]:
            largest = right
        if largest != ind:
            nums[largest],nums[ind] = nums[ind],nums[largest]
            self.heapifyd(nums,n,largest)
    def sortArray(self, nums: list[int]) -> list[int]:
        n = len(nums)

        for i in range(n//2-1,-1,-1):
            self.heapifyd(nums,n,i)
        
        for last_ind in range(n-1,0,-1):
            nums[0],nums[last_ind] = nums[last_ind],nums[0]
            self.heapifyd(nums,last_ind,0)
        return nums