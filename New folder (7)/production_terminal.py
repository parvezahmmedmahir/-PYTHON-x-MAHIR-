"""
PRODUCTION Premium Terminal - REAL TRADING SYSTEM
Professional signal generator for PROFITABLE trading
"""

import asyncio
import os
from datetime import datetime
from real_quotex_api import RealQuotexAPI
from real_signal_generator import RealSignalGenerator


class ProductionTerminal:
    """
    PRODUCTION Premium Terminal for REAL TRADING
    Generates profitable signals based on real market data
    """
    
    def __init__(self, email: str, password: str, demo_mode: bool = True):
        self.email = email
        self.password = password
        self.demo_mode = demo_mode
        self.api = None
        self.generator = None
        
        self.timezone = "( +6:00 ) 🇧🇩"
        self.strategy = "1STEP MARTINGALE"
        self.timeframe = "1MINUTE TIMEFRAME"
        self.owner = "@LUX_DOT MAHIR"
    
    def clear_screen(self):
        """Clear terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self):
        """Print production header"""
        now = datetime.now()
        current_time = now.strftime("%H:%M")
        current_date = now.strftime("%Y-%m-%d")
        
        mode_text = "DEMO ACCOUNT" if self.demo_mode else "⚠️  REAL MONEY ACCOUNT"
        
        header = f"""
╔═══════════════════════════════════════════════════════════╗
║     🚀 PRODUCTION QUOTEX TRADING SYSTEM 🚀                ║
║          REAL API • REAL DATA • REAL SIGNALS              ║
╚═══════════════════════════════════════════════════════════╝

❈  UTC/GMT :   {self.timezone}
📅 Date: {current_date}
🕐 Current Time: {current_time}

◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇

✅ Connected to REAL Quotex API
💰 Account Mode: {mode_text}
📊 Data Source: LIVE MARKET DATA
🔄 Technical Analysis: REAL-TIME

◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇

❈  STRATEGY: {self.strategy}
❈  TIMEFRAME: {self.timeframe}
❈  MODE: PRODUCTION (REAL SIGNALS)

◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇
"""
        print(header)
    
    async def show_account_info(self):
        """Show real account information"""
        balance = await self.api.get_balance()
        
        print("\n💰 ACCOUNT INFORMATION:")
        print(f"├ Balance: ${balance:,.2f}")
        print(f"├ Mode: {'Demo' if self.demo_mode else 'Real Money'}")
        print(f"└ Status: Active\n")
    
    def print_signals(self, signals: list):
        """Print REAL trading signals"""
        if not signals:
            print("\n⚠️  No high-confidence signals available at this time.")
            print("   Market conditions may not be favorable.\n")
            return
        
        print("\n🎯 REAL TRADING SIGNALS (Based on Live Market Data):\n")
        
        for i, signal in enumerate(signals, 1):
            direction_emoji = "📈" if signal['direction'] == "CALL" else "📉"
            confidence_bar = self._get_confidence_bar(signal['confidence'])
            
            # Signal strength indicator
            if signal['confidence'] >= 85:
                strength = "🔥 VERY STRONG"
            elif signal['confidence'] >= 75:
                strength = "💪 STRONG"
            else:
                strength = "⚡ MODERATE"
            
            print(f"{direction_emoji} Signal #{i}: {signal['asset']}")
            print(f"   ⏰ Entry Time: {signal['time']}")
            print(f"   🎲 Direction: {signal['direction']}")
            print(f"   💪 Confidence: {signal['confidence']}% {confidence_bar}")
            print(f"   💵 Current Price: {signal['current_price']:.5f}")
            print(f"   📊 RSI: {signal['indicators']['rsi']} | MACD: {signal['indicators']['macd']:.5f}")
            print(f"   {strength}")
            
            # Trading recommendation
            if signal['confidence'] >= 85:
                print(f"   ✅ RECOMMENDED - High probability trade")
            elif signal['confidence'] >= 75:
                print(f"   ⚠️  GOOD - Favorable conditions")
            else:
                print(f"   ⚡ CAUTION - Use smaller position size")
            
            print()
    
    def _get_confidence_bar(self, confidence: int) -> str:
        """Generate visual confidence bar"""
        filled = int(confidence / 10)
        empty = 10 - filled
        return "█" * filled + "░" * empty
    
    def print_footer(self):
        """Print trading rules and footer"""
        footer = """
◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇

⛩  PROFESSIONAL TRADING RULES:

✧ RISK MANAGEMENT: Max 1-2% per trade
✧ STOP LOSS: Always use stop loss
✧ BACK 2 BACK 2 LOSS = SKIP NEXT 3 SIGNALS
✧ FOLLOW SIGNALS WITH 75%+ CONFIDENCE
✧ NEVER TRADE WITH EMOTIONS
✧ RESPECT YOUR TRADING PLAN

◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇

⚠️  DISCLAIMER:
Trading involves financial risk. These signals are based on
technical analysis of real market data but do not guarantee
profits. Trade responsibly and never risk more than you can
afford to lose.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━⍟

✧  PYTHON x MAHIR  ✧
✧  PRODUCTION TRADING SYSTEM  ✧

═══❰  OWNER  {self.owner}  💸 ❱══❍⊱
"""
        print(footer)
    
    async def run_single_generation(self):
        """Generate signals once"""
        self.clear_screen()
        self.print_header()
        await self.show_account_info()
        
        print("\n🔍 Analyzing REAL market data...")
        print("📊 Calculating technical indicators...")
        print("🎯 Generating high-confidence signals...\n")
        
        # Generate REAL signals (minimum 70% confidence)
        signals = await self.generator.generate_signals(count=9, min_confidence=70)
        
        self.print_signals(signals)
        self.print_footer()
    
    async def run_continuous_mode(self, interval_minutes: int = 5):
        """Run continuous signal generation"""
        cycle = 0
        
        try:
            while True:
                cycle += 1
                self.clear_screen()
                
                print(f"\n{'='*60}")
                print(f"🔄 GENERATION CYCLE #{cycle}")
                print(f"{'='*60}\n")
                
                self.print_header()
                await self.show_account_info()
                
                print("\n🔍 Analyzing REAL market data...")
                signals = await self.generator.generate_signals(count=9, min_confidence=70)
                
                self.print_signals(signals)
                self.print_footer()
                
                print(f"\n⏰ Next update in {interval_minutes} minutes...")
                print(f"⌨️  Press Ctrl+C to stop\n")
                
                await asyncio.sleep(interval_minutes * 60)
                
        except KeyboardInterrupt:
            print("\n\n🛑 Stopping signal generator...")
            print(f"✅ Total cycles completed: {cycle}")
    
    async def run_menu(self):
        """Run interactive menu"""
        while True:
            self.clear_screen()
            
            mode_text = "DEMO" if self.demo_mode else "⚠️  REAL MONEY"
            
            menu = f"""
╔═══════════════════════════════════════════════════════════╗
║     🚀 PRODUCTION QUOTEX TRADING SYSTEM 🚀                ║
║                    MAIN MENU                              ║
╚═══════════════════════════════════════════════════════════╝

💰 Account Mode: {mode_text}
📊 Data Source: REAL MARKET DATA

1. 🎯 Generate Real Signals (Single Batch)
2. 🔄 Start Continuous Generation (5 min interval)
3. 💰 View Account Balance
4. ❌ Exit

═══════════════════════════════════════════════════════════

"""
            print(menu)
            
            choice = input("Select option (1-4): ").strip()
            
            if choice == "1":
                await self.run_single_generation()
                input("\n\nPress Enter to continue...")
            
            elif choice == "2":
                await self.run_continuous_mode(interval_minutes=5)
            
            elif choice == "3":
                balance = await self.api.get_balance()
                print(f"\n💰 Current Balance: ${balance:,.2f}")
                input("\nPress Enter to continue...")
            
            elif choice == "4":
                print("\n👋 Thank you for using Production Trading System!")
                print(f"✧  PYTHON x MAHIR  ✧\n")
                break
            
            else:
                print("\n❌ Invalid option! Please try again.")
                await asyncio.sleep(2)
    
    async def initialize(self):
        """Initialize REAL API connection"""
        print("🚀 Initializing Production Trading System...")
        print("🔌 Connecting to REAL Quotex API...")
        
        # Initialize REAL API
        self.api = RealQuotexAPI(
            email=self.email,
            password=self.password,
            demo_mode=self.demo_mode
        )
        
        connected = await self.api.connect()
        
        if not connected:
            print("❌ Failed to connect to Quotex!")
            return False
        
        # Initialize signal generator
        self.generator = RealSignalGenerator(self.api)
        
        print("✅ Connected successfully!\n")
        await asyncio.sleep(2)
        
        return True
    
    async def shutdown(self):
        """Shutdown and cleanup"""
        if self.api:
            await self.api.close()


async def main():
    """Main entry point for PRODUCTION system"""
    
    # Load credentials from .env file
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except:
        pass
    
    email = os.getenv("QUOTEX_EMAIL")
    password = os.getenv("QUOTEX_PASSWORD")
    demo_mode = os.getenv("DEMO_MODE", "true").lower() == "true"
    
    if not email or not password:
        print("\n❌ ERROR: No credentials found!")
        print("\nPlease create a .env file with:")
        print("QUOTEX_EMAIL=your_email@example.com")
        print("QUOTEX_PASSWORD=your_password")
        print("DEMO_MODE=true")
        return
    
    # Initialize terminal
    terminal = ProductionTerminal(
        email=email,
        password=password,
        demo_mode=demo_mode
    )
    
    # Initialize connection
    if not await terminal.initialize():
        return
    
    try:
        # Run menu
        await terminal.run_menu()
    
    finally:
        # Cleanup
        await terminal.shutdown()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n🛑 Program terminated by user.")
    except Exception as e:
        print(f"\n❌ Error: {e}")
