"""
Premium Quotex Trading Terminal
Professional signal generator with real-time technical analysis
"""

import asyncio
import os
from datetime import datetime
from quotex_api_wrapper import QuotexAPI
from signal_generator import SignalGenerator


class PremiumTerminal:
    """Premium terminal interface for Quotex trading signals"""
    
    def __init__(self):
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
        """Print premium header"""
        now = datetime.now()
        current_time = now.strftime("%H:%M")
        current_date = now.strftime("%Y-%m-%d")
        
        header = f"""
╔═══════════════════════════════════════════════════════════╗
║        🚀 PREMIUM QUOTEX SIGNAL GENERATOR 🚀             ║
║           POWERED BY PYTHON x MAHIR                       ║
╚═══════════════════════════════════════════════════════════╝

❈  UTC/GMT :   {self.timezone}
📅 Date: {current_date}
🕐 Current Time: {current_time}

◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇

✅ Successfully connected to Quotex!
🔄 Real-time market analysis active
📊 Technical indicators: RSI, MACD, SMA, EMA, Bollinger Bands

◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇

❈  STRATEGY: {self.strategy}
❈  TIMEFRAME: {self.timeframe}
❈  MODE: LIVE SIGNALS

◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇
"""
        print(header)
    
    def print_signals(self, signals: list):
        """Print generated signals in premium format"""
        print("\n🎯 PREMIUM TRADING SIGNALS:\n")
        
        for i, signal in enumerate(signals, 1):
            direction_emoji = "📈" if signal['direction'] == "CALL" else "📉"
            confidence_bar = self._get_confidence_bar(signal['confidence'])
            
            print(f"{direction_emoji} Signal #{i}: {signal['asset']}")
            print(f"   ⏰ Time: {signal['time']} | 🎲 Direction: {signal['direction']}")
            print(f"   💪 Confidence: {signal['confidence']}% {confidence_bar}")
            print(f"   📊 RSI: {signal['indicators']['rsi']} | MACD: {signal['indicators']['macd']:.5f}")
            
            # Recommendation based on confidence
            if signal['confidence'] >= 80:
                print(f"   ✅ STRONG SIGNAL - High probability trade")
            elif signal['confidence'] >= 70:
                print(f"   ⚠️  MODERATE SIGNAL - Use caution")
            else:
                print(f"   ⚡ WEAK SIGNAL - Consider skipping")
            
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

⛩  RISK MANAGEMENT RULES:

✧ MUST USE SAFETY MARGIN (1-2% per trade)
✧ BACK 2 BACK 2 LOSS = SKIP NEXT 3 SIGNALS
✧ NEVER TRADE WITH EMOTIONS
✧ FOLLOW MONEY MANAGEMENT STRICTLY
✧ USE DEMO ACCOUNT FOR TESTING

◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇──◇

⚠️  DISCLAIMER:
Trading involves risk. Past performance does not guarantee
future results. Use signals as guidance, not guarantees.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━⍟

✧  PYTHON x MAHIR  ✧
✧  PREMIUM TRADING SYSTEM  ✧

═══❰  OWNER  {self.owner}  💸 ❱══❍⊱
"""
        print(footer)
    
    async def run_single_generation(self):
        """Run single signal generation"""
        self.clear_screen()
        self.print_header()
        
        print("\n🔍 Analyzing market data...")
        print("📊 Calculating technical indicators...")
        print("🎯 Generating premium signals...\n")
        
        # Generate signals
        signals = await self.generator.generate_signals(count=9)
        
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
                
                print("\n🔍 Analyzing market data...")
                signals = await self.generator.generate_signals(count=9)
                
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
            
            menu = """
╔═══════════════════════════════════════════════════════════╗
║        🚀 PREMIUM QUOTEX SIGNAL GENERATOR 🚀             ║
║                    MAIN MENU                              ║
╚═══════════════════════════════════════════════════════════╝

1. 🎯 Generate Single Signal Batch
2. 🔄 Start Continuous Generation (5 min interval)
3. ⚡ Quick Signals (Generate Now)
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
                await self.run_single_generation()
                input("\n\nPress Enter to continue...")
            
            elif choice == "4":
                print("\n👋 Thank you for using Premium Quotex Signal Generator!")
                print(f"✧  PYTHON x MAHIR  ✧\n")
                break
            
            else:
                print("\n❌ Invalid option! Please try again.")
                await asyncio.sleep(2)
    
    async def initialize(self):
        """Initialize API and generator"""
        print("🚀 Initializing Premium Terminal...")
        print("🔌 Connecting to Quotex API...")
        
        # Initialize API
        self.api = QuotexAPI(demo_mode=True)
        connected = await self.api.connect()
        
        if not connected:
            print("❌ Failed to connect to Quotex!")
            return False
        
        # Initialize signal generator
        self.generator = SignalGenerator(self.api)
        
        print("✅ Initialization complete!\n")
        await asyncio.sleep(1)
        
        return True
    
    async def shutdown(self):
        """Shutdown and cleanup"""
        if self.api:
            await self.api.close()


async def main():
    """Main entry point"""
    terminal = PremiumTerminal()
    
    # Initialize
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
