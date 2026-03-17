class Twitter:

    def __init__(self):
        self.users = defaultdict(list)
        self.posts = defaultdict(list)
        self.time = 0
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        
        self.posts[userId].append((self.time, tweetId))
        self.time += 1
        if len(self.posts[userId]) > 10:
            self.posts[userId].pop(0)
        

    def getNewsFeed(self, userId: int) -> List[int]:
        
        heap = []
        for post in self.posts[userId]:
            heapq.heappush(heap, post)
        for poster in self.users[userId]:
            for post in self.posts[poster]:
                heapq.heappush(heap, post)

                if len(heap) > 10:
                    heapq.heappop(heap)
        res = []
        heap = sorted(heap, reverse = True)
        for post in heap:
            res.append(post[1])
        return res
    def follow(self, followerId: int, followeeId: int) -> None:
        
        if followerId == followeeId:
            return
        if followeeId in self.users[followerId]:
            return
        else:
            self.users[followerId].append(followeeId)
        
        #print(self.users)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.users[followerId]:
            self.users[followerId].remove(followeeId)
             



# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)