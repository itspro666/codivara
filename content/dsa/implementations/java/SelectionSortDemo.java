import java.util.*;
public class SelectionSortDemo {public static void main(String[]a){int[]v={64,25,12,22,11};for(int i=0;i<v.length;i++){int m=i;for(int j=i+1;j<v.length;j++)if(v[j]<v[m])m=j;int t=v[i];v[i]=v[m];v[m]=t;}System.out.println(String.join(" ",Arrays.stream(v).mapToObj(String::valueOf).toList()));}}
