
import java.io.*;
import java.nio.file.*;
import java.util.*;

public class Pass1 {

    public static void main(String[] args) throws Exception {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter input assembly filename (e.g. input.txt): ");
        String fname = sc.nextLine().trim();
        List<String> lines = Files.readAllLines(Paths.get(fname));
        Map<String, Integer> symtab = new LinkedHashMap<>();
        Map<String, Integer> littab = new LinkedHashMap<>();
        List<String> intermediate = new ArrayList<>();
        List<String> pooltab = new ArrayList<>();
        int loc = 0;
        boolean startFound = false;
        for (String raw : lines) {
            String s = raw.trim();
            if (s.isEmpty()) {
                continue;
            }
            String[] tokens = s.split("\\s+");
            if (tokens[0].equalsIgnoreCase("start")) {
                loc = Integer.parseInt(tokens[1]);
                startFound = true;
                continue;
            }
            if (!startFound) {
                continue;
            }
            if (tokens[0].endsWith(":")) {
                String label = tokens[0].substring(0, tokens[0].length() - 1);
                symtab.put(label, loc);
                s = s.substring(tokens[0].length()).trim();
                if (s.isEmpty()) {
                    intermediate.add(loc + " : NOP");
                    loc++;
                    continue;
                }
                tokens = s.split("\\s+");
            }
            String op = tokens[0].toLowerCase();
            if (op.equals("end")) {
                for (String l : pooltab) {
                    littab.put(l, loc);
                    intermediate.add(loc + " : " + l);
                    loc++;
                }
                pooltab.clear();
                intermediate.add(loc + " : END");
                break;
            } else if (op.equals("ltorg")) {
                for (String l : pooltab) {
                    littab.put(l, loc);
                    intermediate.add(loc + " : " + l);
                    loc++;
                }
                pooltab.clear();
            } else if (op.equals("origin")) {
                if (tokens.length > 1) {
                    String ref = tokens[1];
                    if (symtab.containsKey(ref)) {
                        loc = symtab.get(ref); 
                    }else {
                        loc = Integer.parseInt(ref);
                    }
                }
            } else if (op.equals("equ")) {
                if (tokens.length == 3 && symtab.containsKey(tokens[2])) {
                    symtab.put(tokens[0], symtab.get(tokens[2]));
                }
            } else if (op.equals("ds")) {
                symtab.put(tokens[1], loc);
                loc += Integer.parseInt(tokens[2]);
            } else if (op.equals("dc")) {
                symtab.put(tokens[1], loc);
                intermediate.add(loc + " : " + s);
                loc++;
            } else {
                for (String t : tokens) {
                    if (t.startsWith("='")) {
                        pooltab.add(t);
                    }
                }
                intermediate.add(loc + " : " + s);
                loc++;
            }
        }
        Files.write(Paths.get("intermediate.txt"), intermediate);
        BufferedWriter bw = new BufferedWriter(new FileWriter("symtab.txt"));
        for (Map.Entry<String, Integer> e : symtab.entrySet()) {
            bw.write(e.getKey() + " " + e.getValue());
            bw.newLine();
        }
        bw.close();
        BufferedWriter bw2 = new BufferedWriter(new FileWriter("littab.txt"));
        for (Map.Entry<String, Integer> e : littab.entrySet()) {
            bw2.write(e.getKey() + " " + e.getValue());
            bw2.newLine();
        }
        bw2.close();
        System.out.println("Pass-I completed. Files generated: intermediate.txt, symtab.txt, littab.txt");
    }
}
