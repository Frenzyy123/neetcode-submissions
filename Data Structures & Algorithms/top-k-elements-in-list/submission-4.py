from collections import deque

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            if num not in freq:
                freq[num] = 0
            freq[num] += 1

        reverse_freq = {}
        for i in range(len(nums),0,-1):
            reverse_freq[i] = []
        
        for i in freq:
            reverse_freq[freq[i]].append(i)

        output = []
        for i in range(len(nums),0,-1):
            if k == 0:
                break
            if reverse_freq[i] == []:
                continue
            else:
                for el in reverse_freq[i]:
                    output.append(el)
                    k -= 1
            
        return output