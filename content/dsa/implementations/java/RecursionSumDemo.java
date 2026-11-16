public class RecursionSumDemo {
    static int sum(int[] a, int index) { return index == a.length ? 0 : a[index] + sum(a, index + 1); }
    public static void main(String[] args) { System.out.println(sum(new int[]{1, -2, 3, 4, 5}, 0)); }
}
