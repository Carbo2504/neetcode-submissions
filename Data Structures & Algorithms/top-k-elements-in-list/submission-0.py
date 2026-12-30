class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums.sort() # sort the original list
        n_list = len(nums)
        occur = {}
        for n in nums:
            if n in occur:
                occur[n] = occur[n] + 1
            else:
                occur[n] = 1
        sorted_occurrencies = sorted(occur, key=lambda x : occur[x])
        print(sorted_occurrencies)
        return sorted_occurrencies[-k:]

        #   [ 1 1 2 2 2 6 7 8]
        #   [  ]