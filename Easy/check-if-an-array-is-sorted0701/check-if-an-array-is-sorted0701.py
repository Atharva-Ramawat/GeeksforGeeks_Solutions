class Solution:
    def isSorted(self, arr) -> bool:
        # code here
        for n in range(len(arr)-1):
            if(arr[n] > arr[n+1]):
                return False
        return True
