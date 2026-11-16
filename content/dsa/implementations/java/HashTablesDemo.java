import java.util.*;
public class HashTablesDemo {
    public static void main(String[] args) {
        Map<String,Integer> counts=new HashMap<>(); for(String word:new String[]{"banana","apple","banana"}) counts.merge(word,1,Integer::sum);
        counts.keySet().stream().sorted().forEach(word -> System.out.println(word+":"+counts.get(word)));
    }
}
