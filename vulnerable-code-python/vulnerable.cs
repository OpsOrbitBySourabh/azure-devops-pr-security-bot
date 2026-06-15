// Intentionally vulnerable demo code (do not deploy)
// Examples: hardcoded secret, insecure crypto, path traversal

using System;
using System.IO;
using System.Security.Cryptography;
using System.Text;

class Vulnerable
{
    // ❌ Hardcoded secret
    static string ApiKey = "ABC123-SUPER-SECRET";

    static void Main(string[] args)
    {
        // ❌ Path traversal
        var filename = args.Length > 0 ? args[0] : "../../etc/passwd";
        var data = File.ReadAllText(Path.Combine("uploads", filename));
        Console.WriteLine(data);

        // ❌ Weak crypto (MD5)
        using var md5 = MD5.Create();
        var hash = md5.ComputeHash(Encoding.UTF8.GetBytes("password"));
        Console.WriteLine(Convert.ToHexString(hash));

        Console.WriteLine(ApiKey);
    }
}
