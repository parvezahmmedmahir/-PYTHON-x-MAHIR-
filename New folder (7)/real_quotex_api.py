"""
REAL Quotex API Wrapper - Production System
Connects to actual Quotex platform for REAL TRADING
"""

import asyncio
import os
from typing import Dict, List, Optional
from datetime import datetime
from quotexpy.stable_api import Quotex


class RealQuotexAPI:
    """
    Production-ready Quotex API wrapper for REAL TRADING
    Connects to actual Quotex platform with real market data
    """
    
    def __init__(self, email: str, password: str, demo_mode: bool = True):
        """
        Initialize Real Quotex API
        
        Args:
            email: Quotex account email
            password: Quotex account password
            demo_mode: True for demo account, False for REAL money account
        """
        self.email = email
        self.password = password
        self.demo_mode = demo_mode
        self.api = None
        self.connected = False
        
        # Asset mapping (Quotex internal IDs)
        self.assets = [
            {"id": 1, "name": "BRLUSD-OTC", "active": True},
            {"id": 2, "name": "USDCOP-OTC", "active": True},
            {"id": 3, "name": "EURUSD-OTC", "active": True},
            {"id": 4, "name": "USDINR-OTC", "active": True},
            {"id": 5, "name": "USDBDT-OTC", "active": True},
            {"id": 6, "name": "MCD-OTC", "active": True},
            {"id": 7, "name": "USDPKR-OTC", "active": True},
            {"id": 8, "name": "USDMXN-OTC", "active": True},
            {"id": 9, "name": "USDTRY-OTC", "active": True},
            {"id": 10, "name": "USDEGP-OTC", "active": True},
            {"id": 11, "name": "USDNGN-OTC", "active": True},
        ]
    
    async def connect(self) -> bool:
        """
        Connect to REAL Quotex API
        
        Returns:
            True if connected successfully, False otherwise
        """
        try:
            print("🔌 Connecting to Quotex API...")
            print(f"📧 Email: {self.email}")
            print(f"🎯 Mode: {'DEMO' if self.demo_mode else '⚠️  REAL MONEY'}")
            
            # Initialize Quotex API
            self.api = Quotex(
                email=self.email,
                password=self.password,
                lang="en"
            )
            
            # Connect to API
            check, reason = await self.api.connect()
            
            if check:
                print("✅ Successfully connected to Quotex!")
                
                # Change to demo or real account
                if self.demo_mode:
                    await self.api.change_account("PRACTICE")
                    print("💰 Using DEMO account")
                else:
                    await self.api.change_account("REAL")
                    print("⚠️  Using REAL MONEY account")
                
                self.connected = True
                return True
            else:
                print(f"❌ Connection failed: {reason}")
                return False
                
        except Exception as e:
            print(f"❌ Error connecting to Quotex: {e}")
            return False
    
    async def get_balance(self) -> float:
        """
        Get REAL account balance
        
        Returns:
            Current account balance
        """
        if not self.connected or not self.api:
            return 0.0
        
        try:
            balance = await self.api.get_balance()
            return float(balance)
        except Exception as e:
            print(f"⚠️  Error getting balance: {e}")
            return 0.0
    
    async def get_all_assets(self) -> List[Dict]:
        """
        Get all available trading assets
        
        Returns:
            List of asset dictionaries
        """
        return self.assets
    
    async def get_candles(self, asset_name: str, period: int = 60, count: int = 100) -> List[Dict]:
        """
        Get REAL historical candle data from Quotex
        
        Args:
            asset_name: Asset name (e.g., "EURUSD-OTC")
            period: Candle period in seconds (60 = 1 minute)
            count: Number of candles to fetch
        
        Returns:
            List of candle dictionaries with OHLC data
        """
        if not self.connected or not self.api:
            print("⚠️  Not connected to Quotex!")
            return []
        
        try:
            # Fetch real candles from Quotex
            candles_data = await self.api.get_candles(asset_name, period, count)
            
            if not candles_data:
                print(f"⚠️  No candle data received for {asset_name}")
                return []
            
            # Convert to our format
            candles = []
            for candle in candles_data:
                candles.append({
                    "time": int(candle.get("time", 0)),
                    "open": float(candle.get("open", 0)),
                    "high": float(candle.get("max", 0)),
                    "low": float(candle.get("min", 0)),
                    "close": float(candle.get("close", 0)),
                    "volume": int(candle.get("volume", 0))
                })
            
            return candles
            
        except Exception as e:
            print(f"⚠️  Error fetching candles for {asset_name}: {e}")
            return []
    
    async def close(self):
        """Close the API connection"""
        if self.api:
            try:
                await self.api.close()
                print("🔌 Disconnected from Quotex")
            except:
                pass
        self.connected = False


# Test function
async def test_real_connection():
    """
    Test REAL Quotex API connection
    ⚠️  You need to provide your credentials!
    """
    print("\n" + "="*60)
    print("Testing REAL Quotex API Connection")
    print("="*60)
    
    # Load credentials from environment or prompt
    email = os.getenv("QUOTEX_EMAIL")
    password = os.getenv("QUOTEX_PASSWORD")
    
    if not email or not password:
        print("\n⚠️  No credentials found!")
        print("Please set environment variables:")
        print("  QUOTEX_EMAIL=your_email@example.com")
        print("  QUOTEX_PASSWORD=your_password")
        print("\nOr create a .env file with these values.")
        return
    
    # Initialize API (DEMO mode for testing)
    api = RealQuotexAPI(email=email, password=password, demo_mode=True)
    
    # Connect
    connected = await api.connect()
    if not connected:
        print("\n❌ Failed to connect!")
        return
    
    # Get balance
    balance = await api.get_balance()
    print(f"\n💰 Account Balance: ${balance:,.2f}")
    
    # Get assets
    assets = await api.get_all_assets()
    print(f"\n📊 Available Assets: {len(assets)}")
    
    # Get real candles
    test_asset = "EURUSD-OTC"
    print(f"\n📈 Fetching REAL candles for {test_asset}...")
    candles = await api.get_candles(test_asset, period=60, count=10)
    
    if candles:
        print(f"\n✅ Received {len(candles)} real candles:")
        for candle in candles[-5:]:
            timestamp = datetime.fromtimestamp(candle['time']).strftime('%H:%M:%S')
            print(f"   {timestamp} | O:{candle['open']:.5f} H:{candle['high']:.5f} L:{candle['low']:.5f} C:{candle['close']:.5f}")
    else:
        print("❌ No candle data received!")
    
    # Close connection
    await api.close()
    print("\n" + "="*60)


if __name__ == "__main__":
    # Load .env file if available
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except:
        pass
    
    asyncio.run(test_real_connection())
