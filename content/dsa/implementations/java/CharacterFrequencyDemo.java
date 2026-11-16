import java.util.*;
public class CharacterFrequencyDemo { public static void main(String[]a){Map<Character,Integer>m=new TreeMap<>();for(char c:"banana".toCharArray())m.merge(c,1,Integer::sum);m.forEach((c,n)->System.out.println(c+":"+n));}}
