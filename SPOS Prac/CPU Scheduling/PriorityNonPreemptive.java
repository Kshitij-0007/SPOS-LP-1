
import java.util.*;

public class PriorityNonPreemptive {

    static class Process {

        String id;
        int at;
        int bt;
        int pr;
        int ct;
        int tat;
        int wt;

        Process(String i, int a, int b, int p) {
            id = i;
            at = a;
            bt = b;
            pr = p;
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
            System.out.print("Priority (lower number = higher priority): ");
            int pr = sc.nextInt();
            ps.add(new Process(id, at, bt, pr));
        }
        int time = 0;
        int completed = 0;
        boolean[] done = new boolean[n];
        while (completed < n) {
            int idx = -1;
            int bestPr = Integer.MAX_VALUE;
            for (int i = 0; i < n; i++) {
                if (!done[i] && ps.get(i).at <= time) {
                    if (ps.get(i).pr < bestPr) {
                        bestPr = ps.get(i).pr;
                        idx = i;
                    }
                }
            }
            if (idx == -1) {
                time++;
                continue;
            }
            Process p = ps.get(idx);
            p.ct = time + p.bt;
            p.tat = p.ct - p.at;
            p.wt = p.tat - p.bt;
            time = p.ct;
            done[idx] = true;
            completed++;
        }
        System.out.println("PID\tAT\tBT\tPR\tCT\tTAT\tWT");
        for (Process p : ps) {
            System.out.printf("%s\t%d\t%d\t%d\t%d\t%d\t%d\n", p.id, p.at, p.bt, p.pr, p.ct, p.tat, p.wt);
        }
    }
}
