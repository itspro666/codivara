public class SlidingWindowDemo {
    public static void main(String[] args) {
        int[] a={2,1,5,1,3,2}; int k=3, sum=0; for(int i=0;i<k;i++) sum+=a[i]; int best=sum;
        for(int right=k;right<a.length;right++){sum+=a[right]-a[right-k];best=Math.max(best,sum);} System.out.println(best);
    }
}
