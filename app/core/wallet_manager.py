[Program Name] SentryWallet
Version: 1.0.0
Author: Cyber Sentry Solutions (cybersentrysolutions.com)
Date: 2025-12-25
Description: Handles wallet creation, import, and balance checking.
from eth_account import Account
from app.utils.helpers import print_info
class WalletManager:
def init(self, web3_connector):
self.w3 = web3_connector.get_web3()
self.current_account = None
def create_wallet(self):
    """Generates a fresh Ethereum account."""
    self.current_account = Account.create()
    return self.current_account

def import_wallet(self, private_key):
    """Imports an account from a private key."""
    try:
        if private_key.startswith("0x"):
            private_key = private_key[2:]
        self.current_account = Account.from_key(private_key)
        return self.current_account
    except Exception as e:
        raise ValueError(f"Invalid private key: {e}")

def get_balance(self):
    """Fetches the ETH balance of the current account."""
    if not self.current_account:
        return 0.0
    
    wei_balance = self.w3.eth.get_balance(self.current_account.address)
    eth_balance = self.w3.from_wei(wei_balance, 'ether')
    return eth_balance

def get_address(self):
    if self.current_account:
        return self.current_account.address
    return None

