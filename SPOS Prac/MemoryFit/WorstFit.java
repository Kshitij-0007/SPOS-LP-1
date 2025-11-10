import java.util.Scanner;

public class WorstFit {
    public static void worstFit(int blockSize[], int m, int processSize[], int n, int allocation[]) {
        for (int i = 0; i < n; i++) {
            allocation[i] = -1;
        }

        for (int i = 0; i < n; i++) {
            int worstIdx = -1;
            
            for (int j = 0; j < m; j++) {
                if (blockSize[j] >= processSize[i]) {
                    if (worstIdx == -1 || blockSize[j] > blockSize[worstIdx]) {
                        worstIdx = j;
                    }
                }
            }

            if (worstIdx != -1) {
                allocation[i] = worstIdx;
                blockSize[worstIdx] -= processSize[i];
            }
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter number of memory blocks: ");
        int m = sc.nextInt();
        int[] blockSize = new int[m];
        int totalMemory = 0;
        
        System.out.println("Enter size of each memory block: ");
        for (int i = 0; i < m; i++) {
            int size = sc.nextInt();
            blockSize[i] = size;
            totalMemory += size;
        }

        System.out.print("Enter number of processes: ");
        int n = sc.nextInt();
        int[] processSize = new int[n];
        int[] allocation = new int[n];
        
        for (int i = 0; i < n; i++) {
            System.out.print("Enter size of process " + (i + 1) + ": ");
            processSize[i] = sc.nextInt();
        }

        worstFit(blockSize, m, processSize, n, allocation);

        System.out.println("\n--- Worst Fit Allocation Results ---");
        System.out.println("Process No.\tProcess Size\tBlock No.");
        
        int usedMemory = 0;
        for (int i = 0; i < n; i++) {
            System.out.print(" " + (i + 1) + "\t\t" + processSize[i] + "\t\t");
            if (allocation[i] != -1) {
                System.out.println(allocation[i] + 1);
                usedMemory += processSize[i];
            } else {
                System.out.println("Not Allocated");
            }
        }
        int totalFragmentation = totalMemory - usedMemory;
        double memoryUsage = (totalMemory > 0) ? ((double) usedMemory / totalMemory) * 100 : 0.0;
        
        System.out.println("\nTotal Initial Memory: " + totalMemory);
        System.out.println("Total Allocated Memory: " + usedMemory);
        System.out.println("Total Fragmentation : " + totalFragmentation);
        System.out.printf("Memory Usage: %.2f%%\n", memoryUsage);
        
        sc.close();
    }
}
// c:\Users\ADMIN\OneDrive\Desktop\Workspace for coding\JAVA\SPOS Prac>cd "c:\Users\ADMIN\OneDrive\Desktop\Workspace for coding\JAVA\SPOS Prac\" && javac WorstFit.java && java WorstFit
// Enter number of memory blocks: 5
// Enter size of each memory block:
// 100 
// 500
// 200
// 300
// 600
// Enter number of processes: 4
// Enter size of process 1: 212
// Enter size of process 2: 417
// Enter size of process 3: 112
// Enter size of process 4: 426

// --- Worst Fit Allocation Results ---
// Process No.     Process Size    Block No.
//  1              212             5
//  2              417             2
//  3              112             5
//  4              426             Not Allocated

// Total Initial Memory: 1700
// Total Allocated Memory: 741
// Total Fragmentation : 959
// Memory Usage: 43.59%
