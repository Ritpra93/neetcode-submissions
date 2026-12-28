class Solution:
    from collections import defaultdict
    def subarraySum(self, nums: List[int], k: int) -> int:
        '''
        result = 0
        for i in range(len(nums)):
            cur_sum = 0
            for j in range(i, len(nums)):
                cur_sum += nums[j]
                print(nums[j], i)
                print(cur_sum)
                if cur_sum == k:
                    result +=1
        return result
        '''
        #key insight for this problem is that prefixsum[j]-prefixsum[i] = k
        #index i+1 to j has sum k
        #count how many earlier positions have prefix sum equal to currentPrefixSum -k
        #hashmap to track prefix sum frequencies
        result = 0
        our_sum = 0
        prefixSums = {0: 1}
        for num in nums:
            our_sum += num
            difference = our_sum - k
            result += prefixSums.get(difference, 0)
            prefixSums[our_sum] = prefixSums.get(our_sum, 0) +1
        return result




       

