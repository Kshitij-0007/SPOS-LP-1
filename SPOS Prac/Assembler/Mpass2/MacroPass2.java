import java.nio.file.*;
import java.util.*;

public class MacroPass2 {
    public static void main(String[] args) throws Exception {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter intermediate file name: ");
        String intermediateFile = sc.nextLine().trim();
        System.out.print("Enter MNT file name: ");
        String mntFile = sc.nextLine().trim();
        System.out.print("Enter MDT file name: ");
        String mdtFile = sc.nextLine().trim();
        System.out.print("Enter ALA file name: ");
        String alaFile = sc.nextLine().trim();

        List<String> intermediate = Files.readAllLines(Paths.get(intermediateFile));
        List<String> mntLines = Files.readAllLines(Paths.get(mntFile));
        List<String> mdtLines = Files.readAllLines(Paths.get(mdtFile));
        List<String> alaLines = Files.readAllLines(Paths.get(alaFile));

        Map<String, Integer> mnt = new LinkedHashMap<>();
        for (String line : mntLines) {
            String[] parts = line.trim().split("\\s+");
            if (parts.length >= 2) mnt.put(parts[0], Integer.parseInt(parts[1]));
        }

        Map<Integer, String> mdt = new LinkedHashMap<>();
        for (String line : mdtLines) {
            String[] parts = line.trim().split("\\s+", 2);
            if (parts.length == 2) mdt.put(Integer.parseInt(parts[0]), parts[1]);
        }

        List<String> ala = new ArrayList<>();
        for (String line : alaLines) ala.add(line.trim());

        List<String> expanded = new ArrayList<>();

        for (String line : intermediate) {
            String[] tokens = line.trim().split("\\s+", 2);
            if (tokens.length == 0 || tokens[0].isEmpty()) continue;
            String macroName = tokens[0];

            if (mnt.containsKey(macroName)) {
                int mdtp = mnt.get(macroName);
                String[] macroArgs = {};
                if (tokens.length > 1) macroArgs = tokens[1].split(",");

                Map<String, String> argMap = new HashMap<>();
                for (int i = 0; i < macroArgs.length && i < ala.size(); i++) {
                    argMap.put(ala.get(i), macroArgs[i].trim());
                }

                for (int i = mdtp; i <= mdt.size(); i++) {
                    if (!mdt.containsKey(i)) break;
                    String mdtLine = mdt.get(i);
                    if (mdtLine.equalsIgnoreCase("MEND")) break;

                    for (Map.Entry<String, String> e : argMap.entrySet()) {
                        mdtLine = mdtLine.replace(e.getKey(), e.getValue());
                    }
                    expanded.add(mdtLine);
                }
            } else {
                expanded.add(line);
            }
        }

        Files.write(Paths.get("expanded_code.txt"), expanded);
        System.out.println("Macro Pass 2 completed. Output file: expanded_code.txt");
    }
}
