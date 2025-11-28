import random
import datetime
import time

# --- CONFIGURATION ---
# You can change these values to customize the output
TIMEZONE = "( +6:00 ) 🇧🇩"
STRATEGY = "1STEP MARTINGALE"
TIMEFRAME = "1MINUTE TIMEFRAME"
OWNER = "@LUX_DOT MAHIR"
NUM_SIGNALS_TO_GENERATE = 9 # How many signals to show at once

# A list of assets to choose from randomly. You can add more.
ASSETS = [
    "BRLUSD-OTC", "USDCOP-OTC", "EURUSD-OTC", "USDINR-OTC",
    "USDBDT-OTC", "MCD-OTC", "USDPKR-OTC", "USDMXN-OTC",
    "USDTRY-OTC", "USDEGP-OTC", "USDNGN-OTC"
]

# --- FUNCTIONS ---

def print_header():
    """Prints the initial connection and time header."""
    # Get current time and format it
    now = datetime.datetime.now()
    current_time_str = now.strftime("%H:%M")
    
    # Print the header elements
    print(f"❈  UTC/GMT :   {TIMEZONE}")
    print("Successfully connected to Quotex!")
    print(f"Current Time: {current_time_str}")
    print("◇──◇──◇──◇──◇──◇──◇")
    print()
    print(f"❈  UTC/GMT :   {TIMEZONE}")
    print(f"Current Time: {current_time_str}")
    print("◇──◇──◇──◇──◇──◇──◇")
    print()
    print(f"❈  UTC/GMT :   {TIMEZONE}")
    print("◇──◇──◇──◇──◇──◇──◇")
    print()
    print(f"❈  UTC/GMT :   {TIMEZONE}")
    print(f"❈  UTC/GMT :   {TIMEZONE}")
    print(f"❈  {STRATEGY}")
    print(f"❈  {TIMEFRAME}")
    print(f"❈  {STRATEGY}")
    print(f"❈  {TIMEFRAME}")
    print()
    print("◇──◇──◇──◇──◇──◇──◇")
    print()

def generate_signals():
    """Generates and prints the list of trading signals."""
    signals = []
    # Start with the current time
    base_time = datetime.datetime.now()
    
    # Generate the specified number of signals
    for i in range(NUM_SIGNALS_TO_GENERATE):
        # Pick a random asset and action (CALL/PUT)
        asset = random.choice(ASSETS)
        action = random.choice(["CALL", "PUT"])
        
        # Generate a future time for the signal.
        # Add a random number of minutes (e.g., between 2 and 20) to the base time for each signal.
        # This makes the times look more natural.
        future_time = base_time + datetime.timedelta(minutes=random.randint(2, 20) + i*2)
        time_str = future_time.strftime("%H:%M")
        
        # Format the signal string
        signal_str = f"⚙️{asset}-{time_str} - {action}"
        signals.append(signal_str)
        
    # Print all generated signals
    for signal in signals:
        print(signal)

def print_footer():
    """Prints the rules and credits footer."""
    print("\n⛩ RULES -")
    print()
    print("✧ MUST BE USE SEFTY MARGIN")
    print("✧ BACK 2 BACK 2 LOSS SKIP MUST")
    print()
    print("━━━━━━━━━━━━━━━━━⍟")
    print()
    print("✧  PYTHON x MAHIR  ✧")
    print()
    print(f"═══❰  OWNER  {OWNER}  💸 ❱══❍⊱")


# --- MAIN EXECUTION ---
if __name__ == "__main__":
    # Run the functions in order to produce the final output
    print_header()
    generate_signals()
    print_footer()
