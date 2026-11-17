// Tiny data access layer for the user lookup service.
function getUserByName(db, name) {
  return db.query("SELECT * FROM users WHERE name = '" + name + "'");
}

module.exports = { getUserByName };
