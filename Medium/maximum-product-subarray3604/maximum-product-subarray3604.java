class Solution {
    int maxProduct(int[] arr) {
        // code here
        int maxsofar = arr[0];
        int minsofar = arr[0];
        int result = arr[0];

        for(int i= 1;i<arr.length;i++){
            int curr = arr[i];

            if(curr < 0){
                int temp = maxsofar;
                maxsofar = minsofar;
                minsofar = temp;
            }

            maxsofar = Math.max(curr , curr * maxsofar);
            minsofar = Math.min(curr , curr* minsofar);

            result = Math.max(result , maxsofar);
        }
        return result;
    }
}
