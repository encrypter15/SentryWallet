[Program Name] SentryWallet
Version: 1.0.0
Author: Cyber Sentry Solutions (cybersentrysolutions.com)
Date: 2025-12-25
Description: Manages Web3 connection logic.
import os
from web3 import Web3
from dotenv import load_dotenv
class BlockchainConnector:
def init(self):
load_dotenv()
self.rpc_url = os.getenv("RPC_URL", "https://www.google.com/url?sa=E&source=gmail&q=http://127.0.0.1:8545")
self.chain_id = int(os.getenv("CHAIN_ID", 1))
self.w3 = Web3(Web3.HTTPProvider(self.rpc_url))
def is_connected(self):
    """Check if connected to the blockchain provider."""
    return self.w3.is_connected()

def get_web3(self):
    """Return the Web3 instance."""
    return self.w3

def get_chain_id(self):
    """Return the configured Chain ID."""
    return self.chain_id

