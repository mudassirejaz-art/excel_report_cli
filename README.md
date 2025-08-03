<!--
  Title: Excel Report CLI Tool
  Description: A Python CLI tool to generate Excel reports from SQLite data. Fast, lightweight, and easy to use in WSL environments.
-->

# Excel Report CLI Tool 🧾

**A simple and efficient Python 3.12 CLI utility to generate Excel reports from SQLite databases**, designed to run smoothly in WSL / Linux environments without needing any Windows‑side installations.

### 🚀 Why use this?
- Instantly turn your SQLite data into `.xlsx` reports via the command‑line  
- Fully compatible with **WSL**, no need for Excel or Python on Windows  
- Built-in **database initialization**, report generation, and modular code structure  

---

## 📦 Installation & Setup

```bash
# Clone the repository
git clone https://github.com/<YOUR-USERNAME>/excel-report-cli.git
cd excel-report-cli

# Activate WSL virtualenv
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
