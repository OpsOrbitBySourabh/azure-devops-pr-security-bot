// Intentionally vulnerable demo code (do not deploy)
// Examples: command injection, XSS, insecure randomness

const http = require('http');
const url = require('url');
const { exec } = require('child_process');

http.createServer((req, res) => {
  const q = url.parse(req.url, true).query;

  // ❌ Command injection
  const host = q.host || 'localhost';
  exec('ping -c 1 ' + host, (err, stdout, stderr) => {
    // ❌ Reflected XSS
    const name = q.name || '<img src=x onerror=alert(1)>';

    // ❌ Weak randomness for tokens
    const token = Math.random().toString(16).slice(2);

    res.writeHead(200, { 'Content-Type': 'text/html' });
    res.end(`Hello ${name}<br/>Token: ${token}<pre>${stdout || stderr || err || ''}</pre>`);
  });
}).listen(3000);

console.log('Vulnerable server listening on :3000');
