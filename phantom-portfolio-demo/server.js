// server.js
// Simple demo API server. In-memory state. DO NOT USE IN PRODUCTION.

const express = require('express');
const bodyParser = require('body-parser');
const cors = require('cors');
const { v4: uuidv4 } = require('uuid');

const app = express();
app.use(cors());
app.use(bodyParser.json());
app.use(express.static('public'));

// --- In-memory DB (demo only) ---
const users = {}; // userId => {id, name, balance, portfolio: {symbol: {amount, avgPrice}}}
const MARKETS = {
  SOL: { symbol: 'SOL', price: 55.12 },
  BTC: { symbol: 'BTC', price: 47000 },
  ETH: { symbol: 'ETH', price: 3200 }
};

// helper to calculate portfolio (value)
function portfolioValue(portfolio) {
  let val = 0;
  for (const sym in portfolio) {
    const amount = portfolio[sym].amount || 0;
    const price = MARKETS[sym] ? MARKETS[sym].price : 0;
    val += amount * price;
  }
  return val;
}

// create demo user
const demoUserId = uuidv4();
users[demoUserId] = {
  id: demoUserId,
  name: 'Demo Wallet',
  balance: 10000.00, // USD simulated stablecoins
  portfolio: {
    SOL: { amount: 10, avgPrice: 40 },
    BTC: { amount: 0.05, avgPrice: 30000 },
    ETH: { amount: 0.5, avgPrice: 2500 }
  }
};

// GET markets
app.get('/api/markets', (req, res) => {
  res.json(MARKETS);
});

// Simulate wallet connect: returns demo user
app.post('/api/connect', (req, res) => {
  // In a real app you'd authenticate / read wallet address
  res.json({ ok: true, user: users[demoUserId] });
});

// Get user balance + portfolio summary
app.get('/api/user/:id', (req, res) => {
  const u = users[req.params.id];
  if (!u) return res.status(404).json({ error: 'User not found' });
  const portVal = portfolioValue(u.portfolio);
  res.json({
    id: u.id,
    name: u.name,
    balance: u.balance,
    portfolio: u.portfolio,
    portfolioValue: +portVal.toFixed(2),
    totalNet: +((u.balance + portVal)).toFixed(2)
  });
});

// Invest endpoint (simulated): buy a market symbol with USD balance
app.post('/api/invest', (req, res) => {
  const { userId, symbol, usdAmount } = req.body;
  if (!userId || !symbol || !usdAmount) return res.status(400).json({ error: 'missing params' });
  const user = users[userId];
  if (!user) return res.status(404).json({ error: 'user not found' });

  const market = MARKETS[symbol];
  if (!market) return res.status(400).json({ error: 'unsupported symbol' });

  if (usdAmount <= 0) return res.status(400).json({ error: 'amount must be positive' });
  if (usdAmount > user.balance) return res.status(400).json({ error: 'insufficient balance' });

  // simulate buy: deduct USD, add token amount
  const amountBought = usdAmount / market.price;
  user.balance = +(user.balance - usdAmount).toFixed(6);

  if (!user.portfolio[symbol]) user.portfolio[symbol] = { amount: 0, avgPrice: 0 };

  const existing = user.portfolio[symbol];
  const newTotalAmount = existing.amount + amountBought;
  const newAvgPrice = ((existing.avgPrice * existing.amount) + (market.price * amountBought)) / newTotalAmount;

  user.portfolio[symbol].amount = +newTotalAmount.toFixed(8);
  user.portfolio[symbol].avgPrice = +newAvgPrice.toFixed(2);

  // in a real app you'd record transactions; here we return updated user
  const portVal = portfolioValue(user.portfolio);
  res.json({
    ok: true,
    user: {
      id: user.id,
      name: user.name,
      balance: user.balance,
      portfolio: user.portfolio,
      portfolioValue: +portVal.toFixed(2),
      totalNet: +((user.balance + portVal)).toFixed(2)
    },
    bought: { symbol, amountBought: +amountBought.toFixed(8), price: market.price }
  });
});

// simple endpoint to update market prices (demo - randomize)
app.post('/api/markets/randomize', (req, res) => {
  for (const k in MARKETS) {
    // random churn +/- up to 5%
    const change = (Math.random() * 0.10) - 0.05;
    MARKETS[k].price = +(MARKETS[k].price * (1 + change)).toFixed(2);
  }
  res.json({ ok: true, markets: MARKETS });
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Demo server running on http://localhost:${PORT}`);
  console.log(`Demo user id: ${demoUserId}`);
});
