import java.util.*;
public class QuickSortDemo {
    static void sort(int[] a,int l,int r){if(l>=r)return;int pivot=a[l+(r-l)/2],i=l,j=r;while(i<=j){while(a[i]<pivot)i++;while(a[j]>pivot)j--;if(i<=j){int t=a[i];a[i++]=a[j];a[j--]=t;}}if(l<j)sort(a,l,j);if(i<r)sort(a,i,r);}
    public static void main(String[] args){int[]a={4,2,4,1,9,2,5};sort(a,0,a.length-1);System.out.println(String.join(" ",Arrays.stream(a).mapToObj(String::valueOf).toList()));}
}
