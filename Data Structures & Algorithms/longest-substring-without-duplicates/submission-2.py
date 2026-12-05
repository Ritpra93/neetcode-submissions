class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #string manip, sliding window question
        #might need a max here
        '''
        count = 0
        l,r = 0, 1
        for word in s:
            while r < len(s):
                cur_count = 0
                if s[l] == s[r]:
                    print(s[l])
                    print(s[r])
                    count = max(count, cur_count)
                    l = l+1
                if s[l] != s[r]:
                    print(s[r])
                    r = r+1
                    cur_count = cur_count + 1
            return count       
        ''' #use a set if there is duplicates, forgot about this lol
        repeat_letters = set()
        l = 0
        count = 0
        for lttr in range(len(s)):
        #first pass nothing is in seen, but later on stuff will be added
            while s[lttr] in repeat_letters:
                repeat_letters.remove(s[l])
                l = l+1
            repeat_letters.add(s[lttr])
            count = max(count, len(repeat_letters))
            #din't forget count
        return count


                
            




        