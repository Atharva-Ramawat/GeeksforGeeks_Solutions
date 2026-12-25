class Solution {
    public List<List<Integer>> getSubArrays(int[] arr) {
        // code here
        List<List<Integer>> result = new ArrayList<>();
        
        int n  = arr.length;
        
        for(int i = 0; i<=n;i++){
            
            List<Integer> currentSubarray = new ArrayList<>();
            
            for(int j = i ; j<n;j++){
                currentSubarray.add(arr[j]);    
                result.add(new ArrayList<>(currentSubarray));
            }
            
        }
        return result;
    }
}
