import com.healthmarketscience.jackcess.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

/** Writes the small shop rows with the same SuperCar table names as the large generator. */
public final class ShopSample {
  public static void main(String[] args) throws Exception {
    Path out = Path.of(args[0]), rows = Path.of(args[1]);
    for (Path spec : Files.list(rows).sorted().toList()) {
      String name = spec.getFileName().toString();
      if (!name.endsWith(".rows")) continue;
      try (Database db = DatabaseBuilder.create(Database.FileFormat.V2000, out.resolve(name.replace(".rows", "")).toFile())) {
        Table table = null;
        for (String line : Files.readAllLines(spec, StandardCharsets.UTF_8)) {
          String[] cells = line.split("\t", -1);
          if (cells[0].equals("TABLE")) {
            TableBuilder builder = new TableBuilder(cells[1]);
            for (int i = 2; i < cells.length; i++) builder.addColumn(new ColumnBuilder(cells[i], DataType.TEXT).setLength(100));
            table = builder.toTable(db);
          } else {
            Object[] values = Arrays.copyOfRange(cells, 1, cells.length, Object[].class);
            table.addRow(values);
          }
        }
      }
    }
  }
}
