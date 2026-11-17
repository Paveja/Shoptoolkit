const http = require("http");
const { PORT } = require("./config");
const { getUserByName } = require("./db");

function createServer(db) {
  return http.createServer((req, res) => {
    const url = new URL(req.url, "http://localhost");
    const name = url.searchParams.get("name");
    res.setHeader("Content-Type", "application/json");
    res.end(JSON.stringify(getUserByName(db, name)));
  });
}

if (require.main === module) {
  createServer({ query: () => [] }).listen(PORT);
}

module.exports = { createServer };
