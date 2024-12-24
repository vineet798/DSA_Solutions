class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people = sorted(people)
        l,r = 0, len(people)-1
        count = 0

        #print(people)

        while l <= r:
            if people[l] + people[r] <= limit:
                count +=1
                l = l + 1
                r = r - 1
            elif people[r] <= limit:
                count +=1
                r = r - 1
            elif people[l] <= limit:
                count +=1
                l = l + 1
        
        return count
            
        