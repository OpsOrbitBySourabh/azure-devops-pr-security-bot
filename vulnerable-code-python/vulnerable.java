// Intentionally vulnerable demo code (do not deploy)
// Examples: SQL injection, insecure deserialization

import java.io.*;
import java.sql.*;

public class Vulnerable {
  public static void main(String[] args) throws Exception {
    String user = args.length > 0 ? args[0] : "admin' OR '1'='1";

    // ❌ SQL injection
    Connection conn = DriverManager.getConnection("jdbc:sqlite:sample.db");
    Statement st = conn.createStatement();
    ResultSet rs = st.executeQuery("SELECT * FROM users WHERE name='" + user + "'");
    while (rs.next()) {
      System.out.println("User: " + rs.getString("name"));
    }

    // ❌ Insecure deserialization
    try (ObjectInputStream ois = new ObjectInputStream(new FileInputStream("payload.bin"))) {
      Object obj = ois.readObject();
      System.out.println("Loaded: " + obj);
    }

    st.close();
    conn.close();
  }
}
