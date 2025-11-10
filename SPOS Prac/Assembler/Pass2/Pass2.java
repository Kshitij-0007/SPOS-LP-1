import java.nio.file.*;
import java.util.*;

public class Pass2 {
    public static void main(String[] args) throws Exception {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter intermediate filename (e.g. intermediate.txt): ");
        String interFile = sc.nextLine().trim();
        System.out.print("Enter symbol table filename (e.g. symtab.txt): ");
        String symFile = sc.nextLine().trim();
        System.out.print("Enter literal table filename (e.g. littab.txt): ");
        String litFile = sc.nextLine().trim();

        List<String> intermediate = Files.readAllLines(Paths.get(interFile));
        Map<String, Integer> symtab = new LinkedHashMap<>();
        Map<String, Integer> littab = new LinkedHashMap<>();

        for (String line : Files.readAllLines(Paths.get(symFile))) {
            String[] parts = line.trim().split("\\s+");
            if (parts.length == 2)
                symtab.put(parts[0], Integer.parseInt(parts[1]));
        }

        for (String line : Files.readAllLines(Paths.get(litFile))) {
            String[] parts = line.trim().split("\\s+");
            if (parts.length == 2)
                littab.put(parts[0], Integer.parseInt(parts[1]));
        }

        List<String> machineCode = new ArrayList<>();

        for (String line : intermediate) {
            String[] parts = line.split(":");
            if (parts.length < 2) continue;
            String instruction = parts[1].trim();
            String[] tokens = instruction.split("\\s+");
            String op = tokens[0].toLowerCase();

            if (op.equals("nop")) continue;
            if (op.equals("ds") || op.equals("dc")) {
                machineCode.add(parts[0].trim() + " : -");
                continue;
            }
            if (tokens.length == 3) {
                String reg = tokens[1];
                String operand = tokens[2];
                int addr = 0;
                if (symtab.containsKey(operand)) addr = symtab.get(operand);
                else if (littab.containsKey(operand)) addr = littab.get(operand);
                else if (operand.matches("=\\d+")) addr = Integer.parseInt(operand.substring(1));
                machineCode.add(parts[0].trim() + " : (" + reg + ", " + addr + ")");
            } else {
                machineCode.add(parts[0].trim() + " : -");
            }
        }

        Files.write(Paths.get("machinecode.txt"), machineCode);
        System.out.println("Pass-II completed. File generated: machinecode.txt");
    }
}
