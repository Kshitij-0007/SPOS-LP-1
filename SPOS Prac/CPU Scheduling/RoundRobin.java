
import java.util.*;

public class RoundRobin {

    static class Process {

        String id;
        int at;
        int bt;
        int rt;
        int ct;
        int tat;
        int wt;

        Process(String i, int a, int b) {
            id = i;
            at = a;
            bt = b;
            rt = b;
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter number of processes: ");
        int n = sc.nextInt();
        List<Process> ps = new ArrayList<>();
        for (int i = 1; i <= n; i++) {
            System.out.print("Enter Process ID: ");
            String id = sc.next();
            System.out.print("Arrival Time: ");
            int at = sc.nextInt();
            System.out.print("Burst Time: ");
            int bt = sc.nextInt();
            ps.add(new Process(id, at, bt));
        }
        System.out.print("Enter Time Quantum: ");
        int tq = sc.nextInt();
        int t = 0;
        int completed = 0;
        Queue<Integer> q = new LinkedList<>();
        boolean[] inq = new boolean[n];
        while (completed < n) {
            for (int i = 0; i < n; i++) {
                if (!inq[i] && ps.get(i).at <= t) {
                    q.add(i);
                    inq[i] = true;
                }
            }
            if (q.isEmpty()) {
                t++;
                continue;
            }
            int idx = q.poll();
            Process p = ps.get(idx);
            int exec = Math.min(tq, p.rt);
            p.rt -= exec;
            t += exec;
            for (int i = 0; i < n; i++) {
                if (!inq[i] && ps.get(i).at <= t) {
                    q.add(i);
                    inq[i] = true;
                }
            }
            if (p.rt > 0) {
                q.add(idx); 
            }else {
                p.ct = t;
                p.tat = p.ct - p.at;
                p.wt = p.tat - p.bt;
                completed++;
            }
        }
        System.out.println("PID\tAT\tBT\tCT\tTAT\tWT");
        for (Process p : ps) {
            System.out.printf("%s\t%d\t%d\t%d\t%d\t%d\n", p.id, p.at, p.bt, p.ct, p.tat, p.wt);
        }
    }
}
