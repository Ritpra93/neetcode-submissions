class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        #so basically find a duplicate at different indicies
        #duplicates = set, but confused since I want to track indicies
        #have to track indicies, so yes was a hashmap
        '''
        for i in range(0, len(nums)):
            for j in range(i+1, min(len(nums), i+k+1)):
                if nums[i] == nums[j]:
                    return True
        return False
        '''
        rec_ind_map = {}
        for i in range(len(nums)):
            if nums[i] in rec_ind_map and i- rec_ind_map[nums[i]] <= k:
                return True
            rec_ind_map[nums[i]] = i # only need to keep the current index what i was stuck on
        return False
   



            
          

        
        