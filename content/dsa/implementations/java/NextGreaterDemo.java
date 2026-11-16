import java.util.*;
public class NextGreaterDemo {public static void main(String[]a){int[]v={2,1,2,4,3},o=new int[v.length];Arrays.fill(o,-1);Deque<Integer>s=new ArrayDeque<>();for(int i=0;i<v.length;i++){while(!s.isEmpty()&&v[s.peek()]<v[i])o[s.pop()]=v[i];s.push(i);}System.out.println(String.join(" ",Arrays.stream(o).mapToObj(String::valueOf).toList()));}}
