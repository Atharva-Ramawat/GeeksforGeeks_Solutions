class Solution {
    public ArrayList<Integer> findMajority(int[] arr) {
        // code here
        ArrayList<Integer> ar = new ArrayList<>();
        Arrays.sort(arr);
        int count =1;
        
        for(int i =0 ;i<arr.length-1;i++){
            if (arr[i] == arr[i+1]){
                count++;
            }
            else {if( count > (arr.length/3)){
                ar.add(arr[i]);
            }
            count =1;
            }
        }
        if (count > (arr.length / 3)) {
            ar.add(arr[arr.length - 1]);
        }
        return ar;
    }
}
