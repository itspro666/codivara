public class LinkedListDemo {
    static class Node { int value; Node next; Node(int value) { this.value = value; } }
    public static void main(String[] args) {
        Node head = new Node(10), tail = head;
        tail.next = new Node(20); tail = tail.next;
        tail.next = new Node(30);
        StringBuilder out = new StringBuilder();
        for (Node current = head; current != null; current = current.next) { if (out.length() > 0) out.append(' '); out.append(current.value); }
        System.out.println(out);
    }
}
