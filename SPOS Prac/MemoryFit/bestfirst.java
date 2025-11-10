import java.util.*;

public class bestfirst {

    public static int[] firstFit(int[] blocks, int[] req) {
        int[] res = new int[req.length];
        Arrays.fill(res, -1);
        for (int i = 0; i < req.length; i++) {
            for (int j = 0; j < blocks.length; j++) {
                if (blocks[j] >= req[i]) {
                    res[i] = j;
                    blocks[j] -= req[i];
                    break;
                }
            }
        }
        return res;
    }

    public static int[] bestFit(int[] blocks, int[] req) {
        int[] res = new int[req.length];
        Arrays.fill(res, -1);
        for (int i = 0; i < req.length; i++) {
            int best = -1;
            for (int j = 0; j < blocks.length; j++) {
                if (blocks[j] >= req[i]) {
                    if (best == -1 || blocks[j] < blocks[best]) {
                        best = j;
                    }
                }
            }
            if (best != -1) {
                res[i] = best;
                blocks[best] -= req[i];
            }
        }
        return res;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter number of memory blocks: ");
        int m = sc.nextInt();
        int[] blocks = new int[m];
        for (int i = 0; i < m; i++) {
            System.out.print("Block " + i + " size: ");
            blocks[i] = sc.nextInt();
        }

        System.out.print("Enter number of processes (requests): ");
        int n = sc.nextInt();
        int[] req = new int[n];
        for (int i = 0; i < n; i++) {
            System.out.print("Request " + i + " size: ");
            req[i] = sc.nextInt();
        }

        int[] first = firstFit(blocks.clone(), req);
        int[] best = bestFit(blocks.clone(), req);

        System.out.println("\nFirst Fit allocations (block indices): " + Arrays.toString(first));
        System.out.println("Best Fit allocations  (block indices): " + Arrays.toString(best));
    }
}
