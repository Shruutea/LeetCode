class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        if len(nums) <= 1:
            return nums

        mid = len(nums)//2
        left_list = self.sortArray(nums[:mid])
        right_list = self.sortArray(nums[mid:])

        return self.merge_sort(left_list, right_list)
    
    def merge_sort(self, left:list[int],right:list[int]) -> list[int]:
        sorted_list = []
        i = j= 0
        while(i<len(left) and j<len(right)):
            if left[i] <= right[j]:
                sorted_list.append(left[i])
                i+=1
            else:
                sorted_list.append(right[j])
                j+=1
        
        sorted_list.extend(left[i:])
        sorted_list.extend(right[j:])

        return sorted_list
    