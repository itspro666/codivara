import java.util.Arrays;
public class ArrayMax { public static void main(String[] args) { int[] values = {8, 3, 11, 5}; System.out.println(Arrays.stream(values).max().orElseThrow()); } }
