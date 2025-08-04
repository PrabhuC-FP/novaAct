## 🚀 Nova Act Python Automation

- This Python project uses Nova Act to automate web tasks like scraping, filling forms, clicking elements, and navigating websites—all in the background (headless mode) without opening a visible browser.
--------------
## 📦 Features
- Headless browser automation
- Real-time element interaction using natural language
- Easy scripting for complex UI actions
- Works with both static and dynamic websites

## 🛠️ Requirements
- Python 3.8+
- Node.js (for Nova backend)
- Nova Act package
- Optional: pyppeteer or playwright for advanced browser support

## 📥 Installation
```bash
# Move the novaAct / Unzip location
cd novaAct

# Install Python dependencies
pip install -r requirements.txt
```

## ⚙️ Configuration
- Update Env file with latest <b>NOVA_ACT_SECRET_KEY</b>

```env
# Get key from https://nova.amazon.com/act
NOVA_ACT_SECRET_KEY=YOUR SECRET KEY
```

## 🧪 Usage
Open Command prompt

```python
cd novaAct # unzip location

# Run the script
python app.py
```

## 📤 Dynamic User Input
```cmd
# Backend mode is Headless mode, Is used to run the script without opening Chrome browser
Enter Backend Mode Yes(Y) / NO (N): 

# Give the required website URL to automate
Enter the website URL to start (e.g. https://www.amazon.com):
```
