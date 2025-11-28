"""
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║     ███╗   ███╗ █████╗ ██╗  ██╗██╗██████╗     ██╗  ██╗            ║
║     ████╗ ████║██╔══██╗██║  ██║██║██╔══██╗    ╚██╗██╔╝            ║
║     ██╔████╔██║███████║███████║██║██████╔╝     ╚███╔╝             ║
║     ██║╚██╔╝██║██╔══██║██╔══██║██║██╔══██╗     ██╔██╗             ║
║     ██║ ╚═╝ ██║██║  ██║██║  ██║██║██║  ██║    ██╔╝ ██╗            ║
║     ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝╚═╝  ╚═╝    ╚═╝  ╚═╝            ║
║                                                                   ║
║              ██████╗ ██╗   ██╗████████╗██╗  ██╗ ██████╗ ███╗   ██╗║
║              ██╔══██╗╚██╗ ██╔╝╚══██╔══╝██║  ██║██╔═══██╗████╗  ██║║
║              ██████╔╝ ╚████╔╝    ██║   ███████║██║   ██║██╔██╗ ██║║
║              ██╔═══╝   ╚██╔╝     ██║   ██╔══██║██║   ██║██║╚██╗██║║
║              ██║        ██║      ██║   ██║  ██║╚██████╔╝██║ ╚████║║
║              ╚═╝        ╚═╝      ╚═╝   ╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝║
║                                                                   ║
║           ██████╗ ██╗   ██╗ ██████╗ ████████╗███████╗██╗  ██╗     ║
║          ██╔═══██╗██║   ██║██╔═══██╗╚══██╔══╝██╔════╝╚██╗██╔╝     ║
║          ██║   ██║██║   ██║██║   ██║   ██║   █████╗   ╚███╔╝      ║
║          ██║▄▄ ██║██║   ██║██║   ██║   ██║   ██╔══╝   ██╔██╗      ║
║          ╚██████╔╝╚██████╔╝╚██████╔╝   ██║   ███████╗██╔╝ ██╗     ║
║           ╚══▀▀═╝  ╚═════╝  ╚═════╝    ╚═╝   ╚══════╝╚═╝  ╚═╝     ║
║                                                                   ║
║              🚀 PREMIUM TRADING SIGNAL GENERATOR 🚀              ║
║                   Professional Edition v1.0                       ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝

MAHIR X PYTHON QUOTEX - Premium Trading System
Real API • Live Data • Profitable Signals
"""

import asyncio
import os
import sys
import time
from datetime import datetime
from colorama import init, Fore, Back, Style

# Initialize colorama for Windows
init(autoreset=True)

# Try to import the real API components
try:
    from real_quotex_api import RealQuotexAPI
    from real_signal_generator import RealSignalGenerator
    REAL_API_AVAILABLE = True
except ImportError:
    REAL_API_AVAILABLE = False


class PremiumLauncher:
    """
    MAHIR X PYTHON QUOTEX - Premium Launcher
    Professional Trading System with Ultimate Design
    """
    
    def __init__(self):
        self.version = "1.0 Professional"
        self.brand = "MAHIR X PYTHON QUOTEX"
        self.api = None
        self.generator = None
        self.email = None
        self.password = None
        self.demo_mode = True
        
    def clear_screen(self):
        """Clear screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_premium_header(self):
        """Print premium branded header"""
        self.clear_screen()
        
        header = f"""
{Fore.CYAN}╔═══════════════════════════════════════════════════════════════════════════╗
║                                                                                      ║
║  {Fore.YELLOW}███╗   ███╗ █████╗ ██╗  ██╗██╗██████╗     ██╗  ██╗{Fore.CYAN}          ║
║  {Fore.YELLOW}████╗ ████║██╔══██╗██║  ██║██║██╔══██╗    ╚██╗██╔╝{Fore.CYAN}          ║
║  {Fore.YELLOW}██╔████╔██║███████║███████║██║██████╔╝     ╚███╔╝{Fore.CYAN}           ║
║  {Fore.YELLOW}██║╚██╔╝██║██╔══██║██╔══██║██║██╔══██╗     ██╔██╗{Fore.CYAN}           ║
║  {Fore.YELLOW}██║ ╚═╝ ██║██║  ██║██║  ██║██║██║  ██║    ██╔╝ ██╗{Fore.CYAN}          ║
║  {Fore.YELLOW}╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝╚═╝  ╚═╝    ╚═╝  ╚═╝{Fore.CYAN}          ║
║                                                                                      ║
║       {Fore.GREEN}██████╗ ██╗   ██╗████████╗██╗  ██╗ ██████╗ ███╗   ██╗{Fore.CYAN}   ║
║       {Fore.GREEN}██╔══██╗╚██╗ ██╔╝╚══██╔══╝██║  ██║██╔═══██╗████╗  ██║{Fore.CYAN}   ║
║       {Fore.GREEN}██████╔╝ ╚████╔╝    ██║   ███████║██║   ██║██╔██╗ ██║{Fore.CYAN}   ║
║       {Fore.GREEN}██╔═══╝   ╚██╔╝     ██║   ██╔══██║██║   ██║██║╚██╗██║{Fore.CYAN}   ║
║       {Fore.GREEN}██║        ██║      ██║   ██║  ██║╚██████╔╝██║ ╚████║{Fore.CYAN}   ║
║       {Fore.GREEN}╚═╝        ╚═╝      ╚═╝   ╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝{Fore.CYAN}   ║
║                                                                                      ║
║    {Fore.MAGENTA}██████╗ ██╗   ██╗ ██████╗ ████████╗███████╗██╗  ██╗{Fore.CYAN}      ║
║   {Fore.MAGENTA}██╔═══██╗██║   ██║██╔═══██╗╚══██╔══╝██╔════╝╚██╗██╔╝{Fore.CYAN}      ║
║   {Fore.MAGENTA}██║   ██║██║   ██║██║   ██║   ██║   █████╗   ╚███╔╝{Fore.CYAN}       ║
║   {Fore.MAGENTA}██║▄▄ ██║██║   ██║██║   ██║   ██║   ██╔══╝   ██╔██╗{Fore.CYAN}       ║
║   {Fore.MAGENTA}╚██████╔╝╚██████╔╝╚██████╔╝   ██║   ███████╗██╔╝ ██╗{Fore.CYAN}      ║
║    {Fore.MAGENTA}╚══▀▀═╝  ╚═════╝  ╚═════╝    ╚═╝   ╚══════╝╚═╝  ╚═╝{Fore.CYAN}      ║
║                                                                                      ║
║       {Fore.WHITE}{Style.BRIGHT}🚀 PREMIUM TRADING SIGNAL GENERATOR 🚀{Fore.CYAN}  ║
║            {Fore.WHITE}Professional Edition v{self.version}{Fore.CYAN}               ║
║                                                                                      ║
╚══════════════════════════════════════════════════════════════════════════════════════╝

{Fore.YELLOW}┌───────────────────────────────────────────────────────────────────┐
│  {Fore.WHITE}{Style.BRIGHT}MAHIR X PYTHON QUOTEX{Fore.YELLOW} - Premium Trading System              │
│  {Fore.GREEN}✓ Real API  {Fore.CYAN}✓ Live Data  {Fore.MAGENTA}✓ Profitable Signals{Fore.YELLOW}                │
└───────────────────────────────────────────────────────────────────┘{Style.RESET_ALL}

{Fore.CYAN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Style.RESET_ALL}
"""
        print(header)
    
    def print_loading_animation(self, text, duration=2):
        """Print loading animation"""
        frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
        end_time = time.time() + duration
        i = 0
        while time.time() < end_time:
            frame = frames[i % len(frames)]
            print(f"\r{Fore.CYAN}{frame} {Fore.WHITE}{text}...{Style.RESET_ALL}", end="", flush=True)
            time.sleep(0.1)
            i += 1
        print(f"\r{Fore.GREEN}✓ {Fore.WHITE}{text}... {Fore.GREEN}Done!{Style.RESET_ALL}")
    
    def load_credentials(self):
        """Load credentials from .env or prompt user"""
        try:
            from dotenv import load_dotenv
            load_dotenv()
            
            self.email = os.getenv("QUOTEX_EMAIL")
            self.password = os.getenv("QUOTEX_PASSWORD")
            demo_mode_str = os.getenv("DEMO_MODE", "true").lower()
            self.demo_mode = demo_mode_str == "true"
            
            if self.email and self.password:
                return True
        except:
            pass
        
        return False
    
    def prompt_credentials(self):
        """Prompt user for credentials"""
        print(f"\n{Fore.YELLOW}╔═══════════════════════════════════════════════════════════════════╗")
        print(f"║  {Fore.WHITE}{Style.BRIGHT}SETUP REQUIRED - First Time Configuration{Fore.YELLOW}                     ║")
        print(f"╚═══════════════════════════════════════════════════════════════════╝{Style.RESET_ALL}\n")
        
        print(f"{Fore.CYAN}Please enter your Quotex credentials:{Style.RESET_ALL}\n")
        
        self.email = input(f"{Fore.GREEN}📧 Email: {Fore.WHITE}")
        self.password = input(f"{Fore.GREEN}🔐 Password: {Fore.WHITE}")
        
        print(f"\n{Fore.YELLOW}Account Mode:{Style.RESET_ALL}")
        print(f"{Fore.GREEN}1. {Fore.WHITE}Demo Account (Recommended for testing)")
        print(f"{Fore.RED}2. {Fore.WHITE}Real Money Account (⚠️  Use with caution!)")
        
        mode_choice = input(f"\n{Fore.CYAN}Select mode (1 or 2): {Fore.WHITE}").strip()
        self.demo_mode = mode_choice != "2"
        
        # Save to .env
        try:
            with open(".env", "w") as f:
                f.write(f"QUOTEX_EMAIL={self.email}\n")
                f.write(f"QUOTEX_PASSWORD={self.password}\n")
                f.write(f"DEMO_MODE={'true' if self.demo_mode else 'false'}\n")
            print(f"\n{Fore.GREEN}✓ Credentials saved to .env file{Style.RESET_ALL}")
        except:
            print(f"\n{Fore.YELLOW}⚠️  Could not save credentials{Style.RESET_ALL}")
        
        time.sleep(1)
    
    async def initialize_system(self):
        """Initialize the trading system"""
        self.print_premium_header()
        
        print(f"\n{Fore.CYAN}╔═══════════════════════════════════════════════════════════════════╗")
        print(f"║  {Fore.WHITE}{Style.BRIGHT}SYSTEM INITIALIZATION{Fore.CYAN}                                          ║")
        print(f"╚═══════════════════════════════════════════════════════════════════╝{Style.RESET_ALL}\n")
        
        # Load credentials
        if not self.load_credentials():
            self.prompt_credentials()
        
        if not self.email or not self.password:
            print(f"\n{Fore.RED}❌ No credentials provided. Exiting...{Style.RESET_ALL}")
            return False
        
        # Check if real API is available
        if not REAL_API_AVAILABLE:
            print(f"\n{Fore.RED}❌ Real API components not found!{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}Please ensure real_quotex_api.py and real_signal_generator.py exist.{Style.RESET_ALL}")
            return False
        
        # Initialize API
        self.print_loading_animation("Connecting to Quotex API", 2)
        
        try:
            self.api = RealQuotexAPI(
                email=self.email,
                password=self.password,
                demo_mode=self.demo_mode
            )
            
            connected = await self.api.connect()
            
            if not connected:
                print(f"\n{Fore.RED}❌ Failed to connect to Quotex!{Style.RESET_ALL}")
                print(f"{Fore.YELLOW}Please check your credentials and internet connection.{Style.RESET_ALL}")
                return False
            
            # Initialize signal generator
            self.print_loading_animation("Initializing signal generator", 1)
            self.generator = RealSignalGenerator(self.api)
            
            # Get account info
            balance = await self.api.get_balance()
            
            print(f"\n{Fore.GREEN}╔═══════════════════════════════════════════════════════════════════╗")
            print(f"║  {Fore.WHITE}{Style.BRIGHT}CONNECTION SUCCESSFUL!{Fore.GREEN}                                        ║")
            print(f"╠═══════════════════════════════════════════════════════════════════╣")
            print(f"║  {Fore.CYAN}📧 Account: {Fore.WHITE}{self.email[:30]}{' '*(37-len(self.email[:30]))}{Fore.GREEN}║")
            print(f"║  {Fore.CYAN}💰 Balance: {Fore.WHITE}${balance:,.2f}{' '*(45-len(f'${balance:,.2f}'))}{Fore.GREEN}║")
            print(f"║  {Fore.CYAN}🎯 Mode: {Fore.WHITE}{'Demo Account' if self.demo_mode else 'Real Money Account'}{' '*(48-len('Demo Account' if self.demo_mode else 'Real Money Account'))}{Fore.GREEN}║")
            print(f"║  {Fore.CYAN}📊 Status: {Fore.WHITE}Active & Ready{' '*42}{Fore.GREEN}║")
            print(f"╚═══════════════════════════════════════════════════════════════════╝{Style.RESET_ALL}\n")
            
            time.sleep(2)
            return True
            
        except Exception as e:
            print(f"\n{Fore.RED}❌ Error: {e}{Style.RESET_ALL}")
            return False
    
    def print_main_menu(self):
        """Print premium main menu"""
        self.print_premium_header()
        
        now = datetime.now()
        current_time = now.strftime("%H:%M:%S")
        current_date = now.strftime("%Y-%m-%d")
        
        mode_text = f"{Fore.GREEN}DEMO ACCOUNT" if self.demo_mode else f"{Fore.RED}⚠️  REAL MONEY"
        
        menu = f"""
{Fore.CYAN}╔═══════════════════════════════════════════════════════════════════╗
║  {Fore.WHITE}{Style.BRIGHT}MAIN CONTROL PANEL{Fore.CYAN}                                             ║
╠═══════════════════════════════════════════════════════════════════╣
║  {Fore.YELLOW}📅 Date: {Fore.WHITE}{current_date}                    {Fore.YELLOW}🕐 Time: {Fore.WHITE}{current_time}{' '*(10)}{Fore.CYAN}║
║  {Fore.YELLOW}💰 Mode: {mode_text}{' '*(48-len('DEMO ACCOUNT' if self.demo_mode else '⚠️  REAL MONEY'))}{Fore.CYAN}║
╚═══════════════════════════════════════════════════════════════════╝{Style.RESET_ALL}

{Fore.YELLOW}┌───────────────────────────────────────────────────────────────────┐
│  {Fore.WHITE}{Style.BRIGHT}SELECT AN OPTION:{Fore.YELLOW}                                                │
└───────────────────────────────────────────────────────────────────┘{Style.RESET_ALL}

{Fore.GREEN}  1. {Fore.WHITE}🎯 Generate Premium Signals {Fore.CYAN}(Single Batch)
{Fore.GREEN}  2. {Fore.WHITE}🔄 Continuous Signal Generation {Fore.CYAN}(Auto-refresh 5min)
{Fore.GREEN}  3. {Fore.WHITE}💰 View Account Balance
{Fore.GREEN}  4. {Fore.WHITE}⚙️  System Information
{Fore.RED}  5. {Fore.WHITE}❌ Exit System

{Fore.CYAN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Style.RESET_ALL}
"""
        print(menu)
    
    def print_signals(self, signals):
        """Print signals with premium design"""
        if not signals:
            print(f"\n{Fore.YELLOW}⚠️  No high-confidence signals available at this time.{Style.RESET_ALL}")
            return
        
        print(f"\n{Fore.CYAN}╔═══════════════════════════════════════════════════════════════════╗")
        print(f"║  {Fore.WHITE}{Style.BRIGHT}🎯 PREMIUM TRADING SIGNALS{Fore.CYAN}                                     ║")
        print(f"║  {Fore.GREEN}Based on Real-Time Market Analysis{Fore.CYAN}                            ║")
        print(f"╚═══════════════════════════════════════════════════════════════════╝{Style.RESET_ALL}\n")
        
        for i, signal in enumerate(signals, 1):
            direction_color = Fore.GREEN if signal['direction'] == "CALL" else Fore.RED
            direction_emoji = "📈" if signal['direction'] == "CALL" else "📉"
            
            # Confidence bar
            filled = int(signal['confidence'] / 10)
            bar = "█" * filled + "░" * (10 - filled)
            
            # Strength
            if signal['confidence'] >= 85:
                strength = f"{Fore.RED}{Style.BRIGHT}🔥 VERY STRONG"
                recommendation = f"{Fore.GREEN}✅ HIGHLY RECOMMENDED"
            elif signal['confidence'] >= 75:
                strength = f"{Fore.YELLOW}{Style.BRIGHT}💪 STRONG"
                recommendation = f"{Fore.GREEN}✅ RECOMMENDED"
            else:
                strength = f"{Fore.CYAN}⚡ MODERATE"
                recommendation = f"{Fore.YELLOW}⚠️  USE CAUTION"
            
            print(f"{Fore.CYAN}┌───────────────────────────────────────────────────────────────────┐")
            print(f"│ {direction_emoji} {Fore.WHITE}{Style.BRIGHT}Signal #{i}: {signal['asset']}{' '*(48-len(signal['asset']))}{Fore.CYAN}│")
            print(f"├───────────────────────────────────────────────────────────────────┤")
            print(f"│ {Fore.YELLOW}⏰ Entry Time:{Fore.WHITE} {signal['time']}{' '*48}{Fore.CYAN}│")
            print(f"│ {Fore.YELLOW}🎲 Direction:{direction_color} {signal['direction']}{' '*(49-len(signal['direction']))}{Fore.CYAN}│")
            print(f"│ {Fore.YELLOW}💪 Confidence:{Fore.WHITE} {signal['confidence']}% {Fore.CYAN}{bar}{' '*39}{Fore.CYAN}│")
            print(f"│ {Fore.YELLOW}💵 Price:{Fore.WHITE} {signal['current_price']:.5f}{' '*(50-len(f'{signal['current_price']:.5f}'))}{Fore.CYAN}│")
            print(f"│ {Fore.YELLOW}📊 RSI:{Fore.WHITE} {signal['indicators']['rsi']} {Fore.YELLOW}| MACD:{Fore.WHITE} {signal['indicators']['macd']:.5f}{' '*(32-len(f"{signal['indicators']['rsi']} | MACD: {signal['indicators']['macd']:.5f}"))}{Fore.CYAN}│")
            print(f"│ {strength}{' '*(56-len('🔥 VERY STRONG' if signal['confidence'] >= 85 else '💪 STRONG' if signal['confidence'] >= 75 else '⚡ MODERATE'))}{Fore.CYAN}│")
            print(f"│ {recommendation}{' '*(56-len('✅ HIGHLY RECOMMENDED' if signal['confidence'] >= 85 else '✅ RECOMMENDED' if signal['confidence'] >= 75 else '⚠️  USE CAUTION'))}{Fore.CYAN}│")
            print(f"└───────────────────────────────────────────────────────────────────┘{Style.RESET_ALL}\n")
    
    async def generate_signals(self):
        """Generate and display signals"""
        self.print_premium_header()
        
        print(f"\n{Fore.CYAN}╔═══════════════════════════════════════════════════════════════════╗")
        print(f"║  {Fore.WHITE}{Style.BRIGHT}GENERATING PREMIUM SIGNALS{Fore.CYAN}                                    ║")
        print(f"╚═══════════════════════════════════════════════════════════════════╝{Style.RESET_ALL}\n")
        
        self.print_loading_animation("Analyzing real-time market data", 2)
        self.print_loading_animation("Calculating technical indicators", 2)
        self.print_loading_animation("Generating high-confidence signals", 2)
        
        signals = await self.generator.generate_signals(count=9, min_confidence=70)
        
        self.print_signals(signals)
        
        print(f"\n{Fore.GREEN}╔═══════════════════════════════════════════════════════════════════╗")
        print(f"║  {Fore.WHITE}{Style.BRIGHT}RISK MANAGEMENT RULES{Fore.GREEN}                                         ║")
        print(f"╠═══════════════════════════════════════════════════════════════════╣")
        print(f"║  {Fore.YELLOW}✧{Fore.WHITE} Max Risk: 1-2% per trade{' '*42}{Fore.GREEN}║")
        print(f"║  {Fore.YELLOW}✧{Fore.WHITE} Always use stop loss{' '*45}{Fore.GREEN}║")
        print(f"║  {Fore.YELLOW}✧{Fore.WHITE} 2 losses in a row = Skip next 3 signals{' '*27}{Fore.GREEN}║")
        print(f"║  {Fore.YELLOW}✧{Fore.WHITE} Trade only 75%+ confidence signals{' '*32}{Fore.GREEN}║")
        print(f"╚═══════════════════════════════════════════════════════════════════╝{Style.RESET_ALL}\n")
        
        print(f"{Fore.CYAN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}         MAHIR X PYTHON QUOTEX - Professional Trading System{Style.RESET_ALL}")
        print(f"{Fore.CYAN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Style.RESET_ALL}\n")
    
    async def run(self):
        """Main run loop"""
        # Initialize system
        if not await self.initialize_system():
            input(f"\n{Fore.YELLOW}Press Enter to exit...{Style.RESET_ALL}")
            return
        
        # Main menu loop
        while True:
            self.print_main_menu()
            
            choice = input(f"{Fore.CYAN}Enter your choice (1-5): {Fore.WHITE}").strip()
            
            if choice == "1":
                await self.generate_signals()
                input(f"\n{Fore.YELLOW}Press Enter to continue...{Style.RESET_ALL}")
            
            elif choice == "2":
                print(f"\n{Fore.YELLOW}Continuous mode - Press Ctrl+C to stop{Style.RESET_ALL}\n")
                try:
                    while True:
                        await self.generate_signals()
                        print(f"\n{Fore.CYAN}⏰ Next update in 5 minutes...{Style.RESET_ALL}")
                        await asyncio.sleep(300)
                except KeyboardInterrupt:
                    print(f"\n\n{Fore.GREEN}✓ Stopped continuous generation{Style.RESET_ALL}")
                    time.sleep(2)
            
            elif choice == "3":
                balance = await self.api.get_balance()
                print(f"\n{Fore.GREEN}╔═══════════════════════════════════════════════════════════════════╗")
                print(f"║  {Fore.WHITE}{Style.BRIGHT}ACCOUNT BALANCE{Fore.GREEN}                                               ║")
                print(f"╠═══════════════════════════════════════════════════════════════════╣")
                print(f"║  {Fore.CYAN}💰 Current Balance: {Fore.WHITE}${balance:,.2f}{' '*(39-len(f'${balance:,.2f}'))}{Fore.GREEN}║")
                print(f"║  {Fore.CYAN}🎯 Account Mode: {Fore.WHITE}{'Demo' if self.demo_mode else 'Real Money'}{' '*(43-len('Demo' if self.demo_mode else 'Real Money'))}{Fore.GREEN}║")
                print(f"╚═══════════════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
                input(f"\n{Fore.YELLOW}Press Enter to continue...{Style.RESET_ALL}")
            
            elif choice == "4":
                print(f"\n{Fore.CYAN}╔═══════════════════════════════════════════════════════════════════╗")
                print(f"║  {Fore.WHITE}{Style.BRIGHT}SYSTEM INFORMATION{Fore.CYAN}                                            ║")
                print(f"╠═══════════════════════════════════════════════════════════════════╣")
                print(f"║  {Fore.YELLOW}System:{Fore.WHITE} MAHIR X PYTHON QUOTEX{' '*38}{Fore.CYAN}║")
                print(f"║  {Fore.YELLOW}Version:{Fore.WHITE} {self.version}{' '*(51-len(self.version))}{Fore.CYAN}║")
                print(f"║  {Fore.YELLOW}API:{Fore.WHITE} Real Quotex API (Live Data){' '*33}{Fore.CYAN}║")
                print(f"║  {Fore.YELLOW}Indicators:{Fore.WHITE} RSI, MACD, SMA, EMA, Bollinger Bands{' '*21}{Fore.CYAN}║")
                print(f"║  {Fore.YELLOW}Min Confidence:{Fore.WHITE} 70%{' '*47}{Fore.CYAN}║")
                print(f"╚═══════════════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
                input(f"\n{Fore.YELLOW}Press Enter to continue...{Style.RESET_ALL}")
            
            elif choice == "5":
                print(f"\n{Fore.CYAN}╔═══════════════════════════════════════════════════════════════════╗")
                print(f"║  {Fore.WHITE}{Style.BRIGHT}SHUTTING DOWN SYSTEM{Fore.CYAN}                                          ║")
                print(f"╚═══════════════════════════════════════════════════════════════════╝{Style.RESET_ALL}\n")
                
                self.print_loading_animation("Closing connections", 1)
                await self.api.close()
                
                print(f"\n{Fore.GREEN}✓ System shutdown complete{Style.RESET_ALL}")
                print(f"\n{Fore.YELLOW}╔═══════════════════════════════════════════════════════════════════╗")
                print(f"║  {Fore.WHITE}{Style.BRIGHT}Thank you for using MAHIR X PYTHON QUOTEX!{Fore.YELLOW}                   ║")
                print(f"║  {Fore.GREEN}Trade safely and profitably!{Fore.YELLOW}                                  ║")
                print(f"╚═══════════════════════════════════════════════════════════════════╝{Style.RESET_ALL}\n")
                break
            
            else:
                print(f"\n{Fore.RED}❌ Invalid choice! Please select 1-5.{Style.RESET_ALL}")
                time.sleep(2)


async def main():
    """Main entry point"""
    try:
        launcher = PremiumLauncher()
        await launcher.run()
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}Program interrupted by user.{Style.RESET_ALL}")
    except Exception as e:
        print(f"\n{Fore.RED}❌ Error: {e}{Style.RESET_ALL}")
        input(f"\n{Fore.YELLOW}Press Enter to exit...{Style.RESET_ALL}")


if __name__ == "__main__":
    asyncio.run(main())
