public class Criba {
    public static void main(String[] args) {
        if (args.length != 1) {
            System.err.println("uso: java Criba N");
            System.exit(1);
        }
        int n = Integer.parseInt(args[0]);
        if (n < 2) { System.out.println(0); return; }

        boolean[] isPrime = new boolean[n + 1];
        java.util.Arrays.fill(isPrime, true);
        isPrime[0] = false;
        isPrime[1] = false;

        for (int i = 2; (long) i * i <= n; i++) {
            if (isPrime[i]) {
                for (int j = i * i; j <= n; j += i) {
                    isPrime[j] = false;
                }
            }
        }

        int count = 0;
        for (int i = 2; i <= n; i++) {
            if (isPrime[i]) count++;
        }

        System.out.println(count);
    }
}
