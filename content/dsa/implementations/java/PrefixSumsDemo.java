public class PrefixSumsDemo {
    public static void main(String[] args) {
        int[] a={3,-2,5,1,6}; int[] prefix=new int[a.length+1];
        for(int i=0;i<a.length;i++) prefix[i+1]=prefix[i]+a[i];
        int left=1,right=3; System.out.println(prefix[right+1]-prefix[left]);
    }
}
