class RandomizedSet:

    def __init__(self):
        self.numMap = {}
        self.nums = []

    def insert(self, val: int) -> bool:
        if val not in self.numMap:
            self.numMap[val] = len(self.nums)
            self.nums.append(val)
            return True
        return False
        

    def remove(self, val: int) -> bool:
        if val not in self.numMap:
            return False
        curr = self.numMap[val]
        last = self.nums[-1]
        self.nums[curr] = last
        self.numMap[last] = curr
        self.nums.pop()
        del self.numMap[val]
        return True


    def getRandom(self) -> int:
        return random.choice(self.nums)
        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()