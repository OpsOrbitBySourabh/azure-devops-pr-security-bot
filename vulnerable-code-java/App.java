public class App {
    public static void main(String[] args) {
        String password = "admin123";
        String userInput = args[0];

        String query = "SELECT * FROM users WHERE id=" + userInput; // SQL injection
        System.out.println(query);
    }
}