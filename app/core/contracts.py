[Program Name] SentryWallet
Version: 1.0.0
Author: Cyber Sentry Solutions (cybersentrysolutions.com)
Date: 2025-12-25
Description: Generic ERC20 Contract interaction logic.
import json
class ContractManager:
def init(self, web3_connector, wallet_manager):
self.w3 = web3_connector.get_web3()
self.wallet_manager = wallet_manager
# Minimal ERC20 ABI
self.erc20_abi = json.loads('[{"constant":true,"inputs":[{"name":"_owner","type":"address"}],"name":"balanceOf","outputs":[{"name":"balance","type":"uint256"}],"payable":false,"stateMutability":"view","type":"function"},{"constant":false,"inputs":[{"name":"_to","type":"address"},{"name":"_value","type":"uint256"}],"name":"transfer","outputs":[{"name":"","type":"bool"}],"payable":false,"stateMutability":"nonpayable","type":"function"},{"constant":true,"inputs":[],"name":"decimals","outputs":[{"name":"","type":"uint8"}],"payable":false,"stateMutability":"view","type":"function"},{"constant":true,"inputs":[],"name":"symbol","outputs":[{"name":"","type":"string"}],"payable":false,"stateMutability":"view","type":"function"}]')
def check_token_balance(self, contract_address):
    """Checks balance of a specific ERC20 token."""
    try:
        checksum_address = self.w3.to_checksum_address(contract_address)
        contract = self.w3.eth.contract(address=checksum_address, abi=self.erc20_abi)
        
        wallet_addr = self.wallet_manager.get_address()
        if not wallet_addr:
            raise Exception("No wallet loaded.")

        # Get decimals
        try:
            decimals = contract.functions.decimals().call()
        except:
            decimals = 18 # Fallback
        
        # Get Symbol
        try:
            symbol = contract.functions.symbol().call()
        except:
            symbol = "TOKEN"

        raw_balance = contract.functions.balanceOf(wallet_addr).call()
        formatted_balance = raw_balance / (10 ** decimals)
        
        return formatted_balance, symbol

    except Exception as e:
        raise e

