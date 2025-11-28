"""
Technical Analysis & Signal Generator
Implements custom indicators and generates trading signals
"""

import asyncio
from typing import Dict, List, Tuple
from datetime import datetime, timedelta
from quotex_api_wrapper import QuotexAPI


class TechnicalAnalysis:
    """Technical analysis indicators for signal generation"""
    
    @staticmethod
    def calculate_sma(prices: List[float], period: int) -> float:
        """Calculate Simple Moving Average"""
        if len(prices) < period:
            return 0.0
        return sum(prices[-period:]) / period
    
    @staticmethod
    def calculate_ema(prices: List[float], period: int) -> float:
        """Calculate Exponential Moving Average"""
        if len(prices) < period:
            return 0.0
        
        multiplier = 2 / (period + 1)
        ema = sum(prices[:period]) / period
        
        for price in prices[period:]:
            ema = (price - ema) * multiplier + ema
        
        return ema
    
    @staticmethod
    def calculate_rsi(prices: List[float], period: int = 14) -> float:
        """Calculate Relative Strength Index"""
        if len(prices) < period + 1:
            return 50.0
        
        gains = []
        losses = []
        
        for i in range(1, len(prices)):
            change = prices[i] - prices[i-1]
            if change > 0:
                gains.append(change)
                losses.append(0)
            else:
                gains.append(0)
                losses.append(abs(change))
        
        avg_gain = sum(gains[-period:]) / period
        avg_loss = sum(losses[-period:]) / period
        
        if avg_loss == 0:
            return 100.0
        
        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))
        
        return rsi
    
    @staticmethod
    def calculate_macd(prices: List[float]) -> Tuple[float, float, float]:
        """Calculate MACD (Moving Average Convergence Divergence)"""
        if len(prices) < 26:
            return 0.0, 0.0, 0.0
        
        ema_12 = TechnicalAnalysis.calculate_ema(prices, 12)
        ema_26 = TechnicalAnalysis.calculate_ema(prices, 26)
        
        macd_line = ema_12 - ema_26
        signal_line = macd_line * 0.9  # Simplified signal line
        histogram = macd_line - signal_line
        
        return macd_line, signal_line, histogram
    
    @staticmethod
    def calculate_bollinger_bands(prices: List[float], period: int = 20, std_dev: int = 2) -> Tuple[float, float, float]:
        """Calculate Bollinger Bands"""
        if len(prices) < period:
            return 0.0, 0.0, 0.0
        
        sma = TechnicalAnalysis.calculate_sma(prices, period)
        
        # Calculate standard deviation
        variance = sum((x - sma) ** 2 for x in prices[-period:]) / period
        std = variance ** 0.5
        
        upper_band = sma + (std_dev * std)
        lower_band = sma - (std_dev * std)
        
        return upper_band, sma, lower_band


class SignalGenerator:
    """Generate trading signals based on technical analysis"""
    
    def __init__(self, api: QuotexAPI):
        self.api = api
        self.ta = TechnicalAnalysis()
    
    async def analyze_asset(self, asset: Dict) -> Dict:
        """Analyze a single asset and generate signal"""
        # Fetch candle data
        candles = await self.api.get_candles(asset['id'], period=60, count=100)
        
        if not candles:
            return None
        
        # Extract close prices
        close_prices = [c['close'] for c in candles]
        current_price = close_prices[-1]
        
        # Calculate indicators
        sma_20 = self.ta.calculate_sma(close_prices, 20)
        sma_50 = self.ta.calculate_sma(close_prices, 50)
        ema_12 = self.ta.calculate_ema(close_prices, 12)
        rsi = self.ta.calculate_rsi(close_prices, 14)
        macd_line, signal_line, histogram = self.ta.calculate_macd(close_prices)
        upper_bb, middle_bb, lower_bb = self.ta.calculate_bollinger_bands(close_prices, 20)
        
        # Determine signal direction and confidence
        signal_direction, confidence = self._generate_signal(
            current_price, sma_20, sma_50, ema_12, rsi, 
            macd_line, signal_line, upper_bb, lower_bb
        )
        
        # Calculate signal time (1-5 minutes in future)
        import random
        signal_time = datetime.now() + timedelta(minutes=random.randint(1, 5))
        
        return {
            'asset': asset['name'],
            'direction': signal_direction,
            'confidence': confidence,
            'time': signal_time.strftime('%H:%M'),
            'current_price': current_price,
            'indicators': {
                'rsi': round(rsi, 2),
                'macd': round(macd_line, 5),
                'sma_20': round(sma_20, 5),
                'sma_50': round(sma_50, 5)
            }
        }
    
    def _generate_signal(self, price: float, sma_20: float, sma_50: float, 
                        ema_12: float, rsi: float, macd: float, 
                        signal: float, upper_bb: float, lower_bb: float) -> Tuple[str, int]:
        """Generate signal direction and confidence based on indicators"""
        
        bullish_signals = 0
        bearish_signals = 0
        
        # Trend analysis
        if price > sma_20 > sma_50:
            bullish_signals += 2
        elif price < sma_20 < sma_50:
            bearish_signals += 2
        
        # RSI analysis
        if rsi < 30:
            bullish_signals += 2  # Oversold
        elif rsi > 70:
            bearish_signals += 2  # Overbought
        elif 40 < rsi < 60:
            bullish_signals += 1  # Neutral zone
        
        # MACD analysis
        if macd > signal:
            bullish_signals += 1
        else:
            bearish_signals += 1
        
        # Bollinger Bands analysis
        if price < lower_bb:
            bullish_signals += 1  # Price at lower band
        elif price > upper_bb:
            bearish_signals += 1  # Price at upper band
        
        # Determine direction
        if bullish_signals > bearish_signals:
            direction = "CALL"
            confidence = min(95, 60 + (bullish_signals * 5))
        else:
            direction = "PUT"
            confidence = min(95, 60 + (bearish_signals * 5))
        
        return direction, confidence
    
    async def generate_signals(self, count: int = 9) -> List[Dict]:
        """Generate multiple trading signals"""
        assets = await self.api.get_all_assets()
        
        # Select random assets
        import random
        selected_assets = random.sample(assets, min(count, len(assets)))
        
        signals = []
        for asset in selected_assets:
            signal = await self.analyze_asset(asset)
            if signal:
                signals.append(signal)
        
        # Sort by confidence
        signals.sort(key=lambda x: x['confidence'], reverse=True)
        
        return signals[:count]


# Test function
async def test_signal_generator():
    """Test the signal generator"""
    print("\n" + "="*60)
    print("Testing Signal Generator")
    print("="*60)
    
    # Initialize API
    api = QuotexAPI(demo_mode=True)
    await api.connect()
    
    # Initialize signal generator
    generator = SignalGenerator(api)
    
    # Generate signals
    print("\n🔍 Generating signals...")
    signals = await generator.generate_signals(count=5)
    
    print(f"\n✅ Generated {len(signals)} signals:\n")
    for i, signal in enumerate(signals, 1):
        print(f"{i}. {signal['asset']}")
        print(f"   Direction: {signal['direction']} | Time: {signal['time']}")
        print(f"   Confidence: {signal['confidence']}%")
        print(f"   RSI: {signal['indicators']['rsi']} | MACD: {signal['indicators']['macd']}")
        print()
    
    await api.close()
    print("="*60)


if __name__ == "__main__":
    asyncio.run(test_signal_generator())
