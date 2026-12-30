class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        lista = []
        listb = [0]*len(nums)
        pre = 1
        post = 1
        for i in range(len(nums)):
            pre *= nums[i]
            lista.append(pre)
            post *= nums[len(nums)-1-i]
            listb[len(nums)-1-i] = post
        for i in range(len(nums)):
            if i == 0:
                nums[i] = listb[i+1]
            elif i == len(nums)-1:
                nums[i] = lista[i-1]
            else:
                nums[i] = lista[i-1]*listb[i+1]
        return nums