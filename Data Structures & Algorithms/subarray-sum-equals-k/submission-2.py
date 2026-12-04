class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        '''
        #subarrays, find the sum first based on the array
        #normally i'd loop through and get each pair
        #assume can do this in one for loop

        #brute force
        #initialize a res = 0
        #for each starting index i, set sum = 0
        #for each ending index j from i to n -1
        #add nums[j] to sum
        #if sum == k, increment res
        #return res
        res = 0 #don't have to return an array remember
        for i in range(len(nums)):
            sum = 0
            for j in range(i, len(nums)):
                sum += nums[j] #creates a running sum for subarrays
                #print(sum)
                #print(i,j)
                if sum == k:
                    res += 1
        return res
        '''
        #optimal solution uses hashmap
        #algorithm is
        #initialize res = 0, curSum = 0, and a hashmap prefixSums with {0:1} representing the empty prefix
        #for each number in the array: add it to curSum,
        #compute diff = curSum -k 
        #add prefixSums[diff] to res (counts subarrays ending here with sum k)
        #increment prefixSums[curSum] by 1
        #return res
        #hashmap gives O(1) lookups
        result = 0
        current_sum = 0
        hashmap_sums = {0: 1}
        for i in range(len(nums)):
            current_sum += nums[i]
            diff = current_sum - k
            result += hashmap_sums.get(diff, 0)
            hashmap_sums[current_sum] = 1 + hashmap_sums.get(current_sum, 0)
        return result

        #instead of get can use if and else


               
               

                


        
        