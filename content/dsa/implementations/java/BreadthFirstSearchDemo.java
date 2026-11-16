import java.util.*;
public class BreadthFirstSearchDemo {
    public static void main(String[] args) {
        int[][] g={{1,2},{0,3},{0,3},{1,2,4},{3}}; boolean[] seen=new boolean[g.length]; Queue<Integer> q=new ArrayDeque<>(); q.add(0); seen[0]=true; List<Integer> out=new ArrayList<>();
        while(!q.isEmpty()){int u=q.remove();out.add(u);for(int v:g[u])if(!seen[v]){seen[v]=true;q.add(v);}} System.out.println(String.join(" ",out.stream().map(String::valueOf).toList()));
    }
}
