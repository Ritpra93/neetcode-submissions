class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #1+4+3+2 = 10 > 9 
        #need 2 
        #25+10+23+4 = 62 > 4
        #should do 62 - 4 = 58 ?
        #create a new array based on array
        '''

        cur_sum = 0
        #max_time_needed = sum(piles), can't do this need to go individually
        speed = 1 #min time intially
        

        while True:
            cur_total = 0
            for pile in piles:
                cur_total += math.ceil(pile/speed)
            if cur_total <= h:
                return speed
            speed +=1
        return speed
        '''
        #don't need to check every speed since total needed decreases as eating speed increases
        left = 1
        right = max(piles) #don't even need to sum
        speed = 1
        while left <= right:
            total_hours = 0
            mid = (left + right) // 2
            for pile in piles:
                total_hours += math.ceil(float(pile) / mid) # have to round up since not a float
            if total_hours <= h:
                speed = mid
                right = mid -1
                #look for something slower
                #[1,2,3,4,5,6] mid, = 6, r = 5 l =1 and so start at right = mid -1 then keep going backwards
            else:
                left = mid +1
                #too slow
        return speed
                
            
                


           
    
    
    




           
        