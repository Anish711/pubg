# 🚀 AutoSQLi Web - Quick Start Guide

## One-Command Setup (Termux/Linux)

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python autosqli_web.py --web
```

Then open: **http://localhost:5000**

---

## 📱 For Termux Users

```bash
# Update packages
pkg update && pkg upgrade

# Install Python and SQLMap
pkg install python git sqlmap

# Install Python dependencies
pip install -r requirements.txt

# Run AutoSQLi
python autosqli_web.py --web
```

---

## 🖥️ For Desktop Users

### Windows
```bash
# Install Python from python.org
# Then in Command Prompt:
pip install -r requirements.txt
python autosqli_web.py --web
```

### Linux/macOS
```bash
pip3 install -r requirements.txt
python3 autosqli_web.py --web
```

---

## 🎯 How to Use (3 Steps)

### Step 1: Upload Dorks
- Click upload area or paste dorks in text box
- Example dorks provided in `dorks.txt`

### Step 2: Start Scan
- Click **"🚀 Start Automated Scan"** button
- Watch real-time progress in dashboard

### Step 3: View Results
- **Vulnerable URLs**: Listed in real-time
- **Database Dumps**: Saved in `dumps/` folder
- **Logs**: Check `autosqli.log` for details

---

## 📊 Dashboard Features

### Live Statistics
- **Dorks Loaded**: Number of search queries
- **Vulnerabilities Found**: SQL injection vulnerabilities
- **Databases Dumped**: Successful SQLMap dumps

### Real-time Updates
- **Progress Log**: Live scanning updates
- **Vulnerable URLs**: Instant vulnerability alerts
- **Database Dumps**: Download links for dumps

---

## 🔧 Command Line Options

```bash
# Default (localhost:5000)
python autosqli_web.py --web

# Custom port
python autosqli_web.py --web --port 8080

# Listen on all interfaces
python autosqli_web.py --web --host 0.0.0.0 --port 5000

# Check version
python autosqli_web.py --version

# Show help
python autosqli_web.py --help
```

---

## 📁 Output Files

After running a scan, you'll find:

```
vuln_links.txt          # List of vulnerable URLs
autosqli.log            # Detailed application logs
autosqli_state.pkl      # Resume state (auto-saved)
dumps/                  # SQLMap database dumps
  ├── <hash1>/          # Dump for URL 1
  ├── <hash2>/          # Dump for URL 2
  └── ...
```

---

## 🐛 Common Issues

### "Module not found"
```bash
pip install -r requirements.txt
```

### "Port already in use"
```bash
python autosqli_web.py --web --port 8080
```

### "SQLMap not found"
```bash
# Termux
pkg install sqlmap

# Linux
sudo apt-get install sqlmap

# Or via pip
pip install sqlmap-python
```

### "Permission denied"
```bash
# Linux/macOS - open firewall port
sudo ufw allow 5000
```

---

## ⚠️ Important Reminders

### Legal & Ethical
- ✅ **ONLY** test systems you own or have permission to test
- ❌ Unauthorized testing is **ILLEGAL**
- 🎓 Educational purposes only
- ⚖️ You are responsible for your actions

### Best Practices
- Always obtain written permission
- Respect rate limits
- Report vulnerabilities responsibly
- Follow responsible disclosure

---

## 🎓 Learning Resources

### Understanding SQL Injection
- Error-based SQLi: Database errors reveal information
- Union-based SQLi: Combine queries to extract data
- Blind SQLi: Infer data without direct output
- Time-based SQLi: Use delays to confirm vulnerabilities

### WAF Detection
- Cloudflare: CDN and security service
- AWS WAF: Amazon Web Application Firewall
- ModSecurity: Open-source WAF
- Akamai: Enterprise security platform

---

## 📞 Need Help?

1. **Check Logs**: `cat autosqli.log`
2. **Read Setup Guide**: `SETUP.md`
3. **Verify Installation**: `python autosqli_web.py --version`
4. **Test Dependencies**: `pip list | grep -i flask`

---

## 🎯 Example Workflow

```bash
# 1. Start the application
python autosqli_web.py --web

# 2. Open browser to http://localhost:5000

# 3. Upload dorks.txt or paste dorks

# 4. Click "Start Automated Scan"

# 5. Monitor progress in real-time

# 6. Review results:
cat vuln_links.txt
ls -la dumps/
tail -f autosqli.log
```

---

## 🌟 Features Highlight

### Automated Pipeline
```
Dorks → Search → Scrape → Filter → Test → Dump
```

### Real-time Dashboard
- Live progress updates
- Instant vulnerability alerts
- Download database dumps
- Beautiful ASCII-art UI

### Smart Detection
- Multiple SQLi payload testing
- WAF detection and identification
- Error pattern matching
- Content-based analysis

---

## 🔒 Security Notice

**This tool is for EDUCATIONAL purposes ONLY.**

Use responsibly. Always follow ethical hacking guidelines and legal requirements.

**स्वचालित SQL इंजेक्शन परीक्षण - केवल अधिकृत परीक्षण के लिए**

---

**Happy Ethical Hacking! 🛡️**

For detailed documentation, see [SETUP.md](SETUP.md)
