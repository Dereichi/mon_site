// Import Express
const express = require('express');
const app = express();
const PORT = 3000;

// Middleware to parse JSON requests
app.use(express.json());

// Example GET route (read data)
app.get('/', (req, res) => {
  res.json({ message: "Welcome to my first API 🚀" });
});

// Example POST route (send data to server)
app.post('/echo', (req, res) => {
  const data = req.body;
  res.json({ you_sent: data });
});

// Example dynamic route (with parameters)
app.get('/hello/:name', (req, res) => {
  const name = req.params.name;
  res.json({ message: `Hello, ${name}! 👋` });
});

// Start server
app.listen(PORT, () => {
  console.log(`✅ API running at http://localhost:${PORT}`);
});
