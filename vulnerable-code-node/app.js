const { exec } = require('child_process');

const API_KEY = "SECRET123";

function run(cmd) {
    exec(cmd); // command injection
}