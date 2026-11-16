import java.util.*;
public class IntervalSchedulingDemo { public static void main(String[]a){int[][]x={{1,3},{2,4},{3,5},{0,7},{5,7}};Arrays.sort(x,Comparator.comparingInt((int[]v)->v[1]).thenComparingInt(v->v[0]));int count=0,last=Integer.MIN_VALUE;for(int[]v:x)if(v[0]>=last){count++;last=v[1];}System.out.println(count);}}
