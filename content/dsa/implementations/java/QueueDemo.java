import java.util.ArrayDeque;
public class QueueDemo { public static void main(String[] args) { ArrayDeque<Integer> queue = new ArrayDeque<>(); queue.addLast(12); queue.addLast(18); queue.addLast(25); System.out.println(queue.removeFirst()); System.out.println(queue.peekFirst()); } }
