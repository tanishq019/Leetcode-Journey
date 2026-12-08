class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        ans=[]
        nums.sort()

        for i in range(len(nums)-2):
            if nums[i]>0:
                break

            if i>0 and nums[i] == nums[i-1]:
                continue
            
            left, right = i+1, len(nums) - 1
            while left<right:
                crr_sum= nums[i] + nums[left] + nums[right]

                if crr_sum == 0:
                    ans.append([nums[i], nums[left], nums[right]])
                    left+=1
                    right-=1

                    while left<right and nums[left] ==nums[left-1]:
                        left+=1

                    while left<right and nums[right] == nums[right+1]:
                        right-=1
                
                elif crr_sum <0:
                    left+=1
                
                else:
                    right-=1
        
        return ans