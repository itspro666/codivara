import java.util.*;
public class MergeSortDemo {
    static int[] sort(int[] a){if(a.length<2)return a;int m=a.length/2;int[] l=sort(Arrays.copyOfRange(a,0,m)),r=sort(Arrays.copyOfRange(a,m,a.length)),o=new int[a.length];int i=0,j=0,k=0;while(i<l.length&&j<r.length)o[k++]=l[i]<=r[j]?l[i++]:r[j++];while(i<l.length)o[k++]=l[i++];while(j<r.length)o[k++]=r[j++];return o;}
    public static void main(String[] args){System.out.println(String.join(" ",Arrays.stream(sort(new int[]{5,2,4,6,1,3})).mapToObj(String::valueOf).toList()));}
}
