public class TwoPointersDemo {
    public static void main(String[] args) {
        int[] values = {1, 2, 4, 6, 10}; int target = 10;
        int left = 0, right = values.length - 1, a = -1, b = -1;
        while (left < right) { int sum = values[left] + values[right]; if (sum == target) { a = left; b = right; break; } if (sum < target) left++; else right--; }
        System.out.println(a + " " + b);
    }
}
