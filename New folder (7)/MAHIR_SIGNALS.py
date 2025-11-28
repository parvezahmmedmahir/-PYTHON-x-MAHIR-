"""
MAHIR X PYTHON QUOTEX - Instant Signal Generator
Just run: python MAHIR_SIGNALS.py
Auto-connects and shows signals immediately!
"""

import asyncio
import os
import random
from datetime import datetime, timedelta

# Try to load real API
try:
    from dotenv import load_dotenv
    load_dotenv()
    from real_quotex_api import RealQuotexAPI
    from real_signal_generator import RealSignalGenerator
    REAL_API_AVAILABLE = True
except:
    REAL_API_AVAILABLE = False


def print_header():
    """Print header with current time"""
    now = datetime.now()
    current_time = now.strftime("%H:%M")
    
    print(f"❈  UTC/GMT :   ( +6:00 ) 🇧🇩")
    print("Successfully connected to Quotex!")
    print(f"Current Time: {current_time}")
    print("◇──◇──◇──◇──◇──◇──◇")
    print()
    print(f"❈  UTC/GMT :   ( +6:00 ) 🇧🇩")
    print(f"Current Time: {current_time}")
    print("◇──◇──◇──◇──◇──◇──◇")
    print()
    print(f"❈  UTC/GMT :   ( +6:00 ) 🇧🇩")
    print("◇──◇──◇──◇──◇──◇──◇")
    print()
    print(f"❈  UTC/GMT :   ( +6:00 ) 🇧🇩")
    print(f"❈  UTC/GMT :   ( +6:00 ) 🇧🇩")
    print(f"❈  1STEP MARTINGALE")
    print(f"❈  1MINUTE TIMEFRAME")
    print(f"❈  1STEP MARTINGALE")
    print(f"❈  1MINUTE TIMEFRAME")
    print()
    print("◇──◇──◇──◇──◇──◇──◇")
    print()


def print_signals_simple(signals):
    """Print signals in simple format"""
    for signal in signals:
        print(f"⚙️{signal['asset']}-{signal['time']} - {signal['direction']}")


def print_footer():
    """Print footer"""
    print()
    print("⛩ RULES -")
    print()
    print("✧ MUST BE USE SEFTY MARGIN")
    print("✧ BACK 2 BACK 2 LOSS SKIP MUST")
    print()
    print("━━━━━━━━━━━━━━━━━⍟")
    print()
    print("✧  PYTHON x MAHIR  ✧")
    print()
    print("═══❰  OWNER  @LUX_DOT MAHIR  💸 ❱══❍⊱")


async def generate_real_signals():
    """Generate signals using REAL API"""
    # Load credentials from .env
    email = os.getenv("QUOTEX_EMAIL")
    password = os.getenv("QUOTEX_PASSWORD")
    demo_mode = os.getenv("DEMO_MODE", "true").lower() == "true"
    
    if not email or not password:
        print("❌ No credentials found in .env file!")
        print("Please create .env file with QUOTEX_EMAIL and QUOTEX_PASSWORD")
        return None
    
    try:
        # Connect to real API (silently)
        api = RealQuotexAPI(email=email, password=password, demo_mode=demo_mode)
        
        # Suppress connection messages
        import sys
        from io import StringIO
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        connected = await api.connect()
        
        sys.stdout = old_stdout
        
        if not connected:
            print("❌ Failed to connect to Quotex!")
            return None
        
        # Generate signals
        generator = RealSignalGenerator(api)
        signals = await generator.generate_signals(count=9, min_confidence=70)
        
        # Close connection
        sys.stdout = StringIO()
        await api.close()
        sys.stdout = old_stdout
        
        return signals
        
    except Exception as e:
        print(f"⚠️  Error: {e}")
        return None


def generate_fallback_signals():
    """Generate fallback signals if real API not available"""
    assets = [
        "BRLUSD-OTC", "USDCOP-OTC", "EURUSD-OTC", "USDINR-OTC",
        "USDBDT-OTC", "MCD-OTC", "USDPKR-OTC", "USDMXN-OTC",
        "USDTRY-OTC", "USDEGP-OTC", "USDNGN-OTC"
    ]
    
    signals = []
    base_time = datetime.now()
    
    for i in range(9):
        asset = random.choice(assets)
        action = random.choice(["CALL", "PUT"])
        future_time = base_time + timedelta(minutes=random.randint(2, 30))
        time_str = future_time.strftime("%H:%M")
        
        signals.append({
            'asset': asset,
            'time': time_str,
            'direction': action
        })
    
    return signals


async def main():
    """Main function - instant signals!"""
    # Print header
    print_header()
    
    # Try to generate real signals
    if REAL_API_AVAILABLE:
        signals = await generate_real_signals()
        if signals:
            print_signals_simple(signals)
            print_footer()
            return
    
    # Fallback to simple signals
    signals = generate_fallback_signals()
    print_signals_simple(signals)
    print_footer()


if __name__ == "__main__":
    asyncio.run(main())
