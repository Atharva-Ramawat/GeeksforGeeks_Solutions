class Solution:
    def updateArray(self, arr):
        n = len(arr)
        if n == 0: return []
        if n == 1: return [arr[0]]
        
        result = [0] * n
        
        for i in range(n):
            if i == 0:
                result[i] = arr[i] * arr[i+1]
            elif i == n - 1:
                result[i] = arr[i] * arr[i-1]
            else:
                result[i] = arr[i-1] * arr[i] * arr[i+1]
        
        # Ensure this return is outside the for loop
        for i in range(n):
            arr[i] = result[i]
            
        return arr
