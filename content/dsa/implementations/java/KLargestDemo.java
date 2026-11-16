import java.util.*;
public class KLargestDemo { public static void main(String[] args) { int[] a={4,1,9,2,8,5,3}; PriorityQueue<Integer> heap=new PriorityQueue<>(Comparator.reverseOrder()); for(int x:a)heap.add(x); for(int i=0;i<3;i++)System.out.print((i==0?"":" ")+heap.remove()); System.out.println(); } }
