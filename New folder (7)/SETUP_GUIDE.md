# 🚀 SETUP GUIDE - Production Trading System

## Step-by-Step Setup for REAL Trading

---

## Step 1: Verify Python 3.12

Check if you have Python 3.12:

```bash
py -3.12 --version
```

You should see: `Python 3.12.x`

✅ If yes, continue to Step 2  
❌ If no, download from: https://www.python.org/downloads/

---

## Step 2: Install Dependencies

Already done! But if needed:

```bash
py -3.12 -m pip install quotexpy python-dotenv
```

---

## Step 3: Create `.env` File

1. Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```

2. Open `.env` in notepad and add your credentials:
   ```env
   QUOTEX_EMAIL=your_actual_email@example.com
   QUOTEX_PASSWORD=your_actual_password
   DEMO_MODE=true
   ```

⚠️  **IMPORTANT:**
- Use your REAL Quotex account credentials
- Start with `DEMO_MODE=true` for safety
- Never share your `.env` file!

---

## Step 4: Test Connection

Test if everything works:

```bash
py -3.12 real_quotex_api.py
```

You should see:
```
✅ Successfully connected to Quotex!
💰 Using DEMO account
💰 Account Balance: $XXXX.XX
```

✅ If you see this, you're ready!  
❌ If error, check your credentials in `.env`

---

## Step 5: Run Production Terminal

```bash
py -3.12 production_terminal.py
```

You'll see the main menu. Select option 1 to generate your first REAL signals!

---

## 🎯 What to Expect

### First Run:
1. System connects to Quotex
2. Shows your account balance
3. Analyzes REAL market data
4. Generates high-confidence signals (70%+)
5. Displays signals with recommendations

### Signal Example:
```
📈 Signal #1: EURUSD-OTC
   ⏰ Entry Time: 22:35
   🎲 Direction: CALL
   💪 Confidence: 87%
   🔥 VERY STRONG
   ✅ RECOMMENDED - High probability trade
```

---

## 🛡️  Safety Tips

1. **Start with DEMO** - Test thoroughly first
2. **Small Positions** - Start with minimum trade size
3. **Follow Signals 75%+** - Only trade high-confidence signals
4. **Use Stop Loss** - Always protect your capital
5. **Risk Management** - Never risk more than 1-2% per trade

---

## 🔄 Switching to Real Account

⚠️  **ONLY AFTER THOROUGH TESTING!**

1. Open `.env` file
2. Change `DEMO_MODE=true` to `DEMO_MODE=false`
3. Save file
4. Restart `production_terminal.py`

**WARNING:** This will use REAL MONEY!

---

## 📞 Troubleshooting

### Problem: "No credentials found"
**Solution:** Create `.env` file with your email and password

### Problem: "Failed to connect"
**Solution:** 
- Check internet connection
- Verify credentials are correct
- Make sure Quotex account is active

### Problem: "Insufficient data"
**Solution:** Try different assets or wait a few minutes

### Problem: "Python 3.12 not found"
**Solution:** Install Python 3.12 from python.org

---

## ✅ Quick Checklist

Before trading:
- [ ] Python 3.12 installed
- [ ] quotexpy library installed
- [ ] `.env` file created with credentials
- [ ] Connection test successful
- [ ] Using DEMO account first
- [ ] Understand the risks
- [ ] Have trading plan ready

---

## 🚀 You're Ready!

Run the production terminal:
```bash
py -3.12 production_terminal.py
```

**Good luck and trade responsibly!** 💰

---

**PYTHON x MAHIR** | Professional Trading System
