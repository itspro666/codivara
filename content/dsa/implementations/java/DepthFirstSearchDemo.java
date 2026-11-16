import java.util.*;
public class DepthFirstSearchDemo {
    static void dfs(int u,int[][] g,boolean[] seen,List<Integer> out){seen[u]=true;out.add(u);for(int v:g[u])if(!seen[v])dfs(v,g,seen,out);}
    public static void main(String[] args){int[][]g={{1,2},{0,3},{0,4},{1},{2}};List<Integer>out=new ArrayList<>();dfs(0,g,new boolean[g.length],out);System.out.println(String.join(" ",out.stream().map(String::valueOf).toList()));}
}
