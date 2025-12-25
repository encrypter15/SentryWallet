[Program Name] SentryWallet
Version: 1.0.0
Author: Cyber Sentry Solutions (cybersentrysolutions.com)
Date: 2025-12-25
Description: Logic for constructing, signing, and broadcasting transactions.
from app.utils.helpers import print_info, print_error
class TransactionManager:
def init(self, web3_connector, wallet_manager):
self.w3 = web3_connector.get_web3()
self.chain_id = web3_connector.get_chain_id()
self.wallet_manager = wallet_manager
def send_eth(self, to_address, amount_eth):
    """Sends ETH to a specified address."""
    account = self.wallet_manager.current_account
    if not account:
        raise Exception("No wallet loaded.")

    try:
        # checksum address
        to_address = self.w3.to_checksum_address(to_address)
        amount_wei = self.w3.to_wei(amount_eth, 'ether')

        # Get nonce
        nonce = self.w3.eth.get_transaction_count(account.address)

        # Build transaction
        tx = {
            'nonce': nonce,
            'to': to_address,
            'value': amount_wei,
            'gas': 21000,
            'gasPrice': self.w3.eth.gas_price,
            'chainId': self.chain_id
        }

        # Sign transaction
        signed_tx = self.w3.eth.account.sign_transaction(tx, account.key)

        # Send transaction
        print_info("Broadcasting transaction...")
        tx_hash = self.w3.eth.send_raw_transaction(signed_tx.rawTransaction)
        
        return self.w3.to_hex(tx_hash)

    except Exception as e:
        raise e

