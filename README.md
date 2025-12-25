# SentryWallet - Enterprise Blockchain Simulator
**Version:** 1.0.0  
**Author:** encrypter15(encrypter15@gmail.com)
Cyber Sentry Solutions (cybersentrysolutions.com)

## Overview
SentryWallet is a professional-grade command-line interface (CLI) wallet and simulator for Ethereum-based networks. It allows users to generate wallets, manage keys, check balances, simulate transactions, and interact with smart contracts using the Web3.py framework.

## Features
- **Wallet Management:** Create new wallets or import via private key.
- **Balance Checking:** Real-time ETH and Token balance retrieval.
- **Transaction Simulator:** Send ETH with gas estimation.
- **Smart Contract Interface:** Interact with ERC-20 tokens.
- **Security:** Local key management (keys are never stored permanently in this simulator version for safety, only in memory or optional encrypted local file).

## Prerequisites
- **Python 3.8+** installed on your system.
- An internet connection.

## Installation Instructions (Non-Technical)

### Windows
1. Download and install Python from [python.org](https://www.python.org/downloads/). Ensure you check **"Add Python to PATH"** during installation.
2. Open the folder containing these files.
3. Hold `Shift` + Right-Click in the folder and select **"Open PowerShell window here"** or **"Open Command Prompt here"**.
4. Run the installation script:
   ```powershell
   pip install -r requirements.txt

 * Rename .env.example to .env. You can leave the default values to use the public Sepolia testnet.
macOS / Linux
 * Open your Terminal.
 * Navigate to this folder.
 * Install dependencies:
   pip3 install -r requirements.txt

 * Rename the configuration file:
   mv .env.example .env

Usage
To start the SentryWallet, run:
python main.py

Follow the on-screen menu instructions.
Disclaimer: This software is for educational and simulation purposes. Always verify code before using real funds on the mainnet.
