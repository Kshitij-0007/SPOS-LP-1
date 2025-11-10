import java.io.*;
import java.util.*;

public class MacroPass1 {
    public static void main(String[] args) throws Exception {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter source file name: ");
        String inputFile = sc.nextLine().trim();

        BufferedReader br = new BufferedReader(new FileReader(inputFile));
        BufferedWriter mntFile = new BufferedWriter(new FileWriter("mnt.txt"));
        BufferedWriter mdtFile = new BufferedWriter(new FileWriter("mdt.txt"));
        BufferedWriter alaFile = new BufferedWriter(new FileWriter("ala.txt"));
        BufferedWriter intermediateFile = new BufferedWriter(new FileWriter("intermediate.txt"));

        Map<String, Integer> MNT = new LinkedHashMap<>();
        List<String> MDT = new ArrayList<>();
        List<String> ALA = new ArrayList<>();

        String line;
        int MDT_PTR = 1;
        boolean inMacro = false;
        String macroName = "";

        while ((line = br.readLine()) != null) {
            line = line.trim();
            if (line.isEmpty()) continue;

            if (line.equalsIgnoreCase("MACRO")) {
                inMacro = true;
                line = br.readLine();
                if (line == null) break;

                String[] parts = line.trim().split("\\s+", 2);
                macroName = parts[0];
                MNT.put(macroName, MDT_PTR);

                ALA.clear();
                if (parts.length > 1) {
                    String[] argsList = parts[1].split(",");
                    for (String arg : argsList) {
                        arg = arg.trim();
                        if (!arg.isEmpty()) {
                            String[] argParts = arg.split("=");
                            ALA.add(argParts[0].trim());
                        }
                    }
                }

                continue;
            }

            if (inMacro) {
                if (line.equalsIgnoreCase("MEND")) {
                    MDT.add(MDT_PTR++ + " MEND");
                    inMacro = false;

                    mntFile.write(macroName + " " + MNT.get(macroName));
                    mntFile.newLine();

                    for (int i = 0; i < ALA.size(); i++) {
                        alaFile.write((i + 1) + " " + ALA.get(i));
                        alaFile.newLine();
                    }
                    continue;
                }

                for (int i = 0; i < ALA.size(); i++) {
                    line = line.replace(ALA.get(i), "&ARG" + (i + 1));
                }

                MDT.add(MDT_PTR++ + " " + line);
            } else {
                intermediateFile.write(line);
                intermediateFile.newLine();
            }
        }

        for (String m : MDT) {
            mdtFile.write(m);
            mdtFile.newLine();
        }

        br.close();
        mntFile.close();
        mdtFile.close();
        alaFile.close();
        intermediateFile.close();

        System.out.println("Macro Pass 1 completed. Files generated: mnt.txt, mdt.txt, ala.txt, intermediate.txt");
    }
}
