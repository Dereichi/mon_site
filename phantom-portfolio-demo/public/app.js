// app.js - frontend logic (vanilla JS)
let USER = null;
let MARKETS = {};
const demoUserIdKey = 'demoUserId';

const $ = (id) => document.getElementById(id);

async function loadMarkets(){
  const res = await fetch('/api/markets');
  MARKETS = await res.json();
  renderMarkets();
  populateSymbolSelect();
}

function renderMarkets(){
  const wrap = $('markets');
  wrap.innerHTML = '';
  for (const k in MARKETS){
    const m = MARKETS[k];
    const el = document.createElement('div');
    el.className = 'market-card';
    el.innerHTML = `<div class="sym">${m.symbol}</div><div class="price">$${Number(m.price).toLocaleString()}</div>`;
    wrap.appendChild(el);
  }
}

function renderTokensList(user){
  const wrap = $('tokensList');
  wrap.innerHTML = '';
  const port = user.portfolio || {};
  for (const sym in port){
    const item = port[sym];
    const price = MARKETS[sym] ? MARKETS[sym].price : 0;
    const value = item.amount * price;
    const node = document.createElement('div');
    node.className = 'token';
    node.innerHTML = `
      <div class="left">
        <div class="logo">${sym[0]}</div>
        <div>
          <div style="font-weight:700">${sym} <span style="color:var(--muted);font-weight:400">(${item.amount})</span></div>
          <div class="meta">Avg $${item.avgPrice} · Current $${price}</div>
        </div>
      </div>
      <div style="text-align:right">
        <div style="font-weight:700">$${value.toFixed(2)}</div>
        <div class="meta">value</div>
      </div>
    `;
    wrap.appendChild(node);
  }
}

function updateBalancesUI(data){
  $('usdBalance').innerText = `$${Number(data.balance).toLocaleString(undefined, {minimumFractionDigits:2, maximumFractionDigits:2})}`;
  $('portVal').innerText = `$${Number(data.portfolioValue).toLocaleString(undefined, {minimumFractionDigits:2, maximumFractionDigits:2})}`;
  $('userName').innerText = data.name || 'Demo Wallet';
}

async function fetchUser(userId){
  const res = await fetch(`/api/user/${userId}`);
  if (!res.ok) throw new Error('user fetch failed');
  return await res.json();
}

async function connectDemo(){
  const res = await fetch('/api/connect', { method:'POST' });
  const body = await res.json();
  if (body.ok){
    USER = body.user;
    localStorage.setItem(demoUserIdKey, USER.id);
    afterConnect();
  }
}

async function afterConnect(){
  if (!USER) return;
  $('connectBtn').style.display = 'none';
  $('connectWrap').innerHTML = '<div class="muted">Connected</div>';
  const fresh = await fetchUser(USER.id);
  USER = fresh;
  updateBalancesUI(USER);
  renderTokensList(USER);
  updateChart(USER);
}

// Chart
let portfolioChart = null;
function updateChart(user){
  const labels = [];
  const data = [];
  const port = user.portfolio || {};
  for (const sym in port){
    labels.push(sym);
    const price = MARKETS[sym] ? MARKETS[sym].price : 0;
    data.push((port[sym].amount * price).toFixed(2));
  }
  const ctx = document.getElementById('portfolioChart').getContext('2d');
  if (portfolioChart) portfolioChart.destroy();
  portfolioChart = new Chart(ctx, {
    type: 'doughnut',
    data: { labels, datasets: [{ data, backgroundColor: ['#7c3aed','#06b6d4','#10b981','#f97316','#ef4444'] }] },
    options: { plugins:{legend:{position:'bottom',labels:{color:'#cbd5e1'}}} }
  });
}

function openModal(){
  $('modal').classList.remove('hidden');
  $('modalErr').innerText = '';
}

function closeModal(){
  $('modal').classList.add('hidden');
}

function populateSymbolSelect(){
  const sel = $('symbolSelect');
  sel.innerHTML = '';
  for (const k in MARKETS){
    const opt = document.createElement('option');
    opt.value = k;
    opt.innerText = `${k} — $${MARKETS[k].price}`;
    sel.appendChild(opt);
  }
}

// Invest flow (simulated)
async function doInvest(){
  const symbol = $('symbolSelect').value;
  const usdAmount = Number($('usdAmount').value);
  const err = $('modalErr');
  err.innerText = '';
  if (!USER) { err.innerText = 'Connect your demo wallet first'; return; }
  if (isNaN(usdAmount) || usdAmount <= 0) { err.innerText = 'Enter a valid amount'; return; }
  try {
    const res = await fetch('/api/invest', {
      method: 'POST',
      headers: {'Content-Type':'application/json'},
      body: JSON.stringify({ userId: USER.id, symbol, usdAmount })
    });
    const body = await res.json();
    if (!res.ok) {
      err.innerText = body.error || 'Invest failed';
      return;
    }
    USER = body.user;
    updateBalancesUI(USER);
    renderTokensList(USER);
    updateChart(USER);
    closeModal();
    alert(`Bought ${body.bought.amountBought} ${symbol} at $${body.bought.price} — (demo)`);
  } catch (e){
    err.innerText = e.message;
  }
}

// Randomize prices (demo) -> refresh UI
async function randomizePrices(){
  await fetch('/api/markets/randomize', { method:'POST' });
  await loadMarkets();
  if (USER) {
    const fresh = await fetchUser(USER.id);
    USER = fresh;
    updateBalancesUI(USER);
    renderTokensList(USER);
    updateChart(USER);
  }
}

// init
document.addEventListener('DOMContentLoaded', async () => {
  $('connectBtn').addEventListener('click', connectDemo);
  $('investBtn').addEventListener('click', openModal);
  $('closeModal').addEventListener('click', closeModal);
  $('cancelInvest').addEventListener('click', closeModal);
  $('doInvest').addEventListener('click', doInvest);
  $('randPrices').addEventListener('click', randomizePrices);

  // try auto-connect if demo user id exists
  const stored = localStorage.getItem(demoUserIdKey);
  await loadMarkets();
  if (stored){
    try {
      const u = await fetchUser(stored);
      USER = u;
      afterConnect();
    } catch(_) {
      // leave disconnected
      $('connectBtn').style.display = 'inline-block';
    }
  }
});
