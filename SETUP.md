# AutoSQLi Web - Setup Guide

## 🔒 Educational Cybersecurity Research Tool
**For Authorized Testing Only | स्वचालित SQL इंजेक्शन परीक्षण**

---

## 📋 Prerequisites

### System Requirements
- Python 3.8 or higher
- pip (Python package manager)
- SQLMap (for database dumping)

### For Termux (Android)
```bash
pkg update && pkg upgrade
pkg install python git
pkg install sqlmap
```

### For Linux/macOS
```bash
# Install Python 3 (if not already installed)
sudo apt-get install python3 python3-pip  # Debian/Ubuntu
# or
brew install python3  # macOS

# Install SQLMap
sudo apt-get install sqlmap  # Debian/Ubuntu
# or
brew install sqlmap  # macOS
# or
pip install sqlmap-python
```

---

## 🚀 Installation

### Step 1: Install Python Dependencies
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install flask flask-socketio cloudscraper beautifulsoup4 lxml aiohttp tqdm fake-useragent colorama python-socketio eventlet
```

### Step 2: Verify SQLMap Installation
```bash
sqlmap --version
```

If SQLMap is not installed, install it:
```bash
pip install sqlmap-python
# or
git clone --depth 1 https://github.com/sqlmapproject/sqlmap.git sqlmap-dev
cd sqlmap-dev
python sqlmap.py --version
```

---

## 🎯 Usage

### Start Web Interface
```bash
python autosqli_web.py --web
```

The server will start on `http://0.0.0.0:5000`

### Custom Port
```bash
python autosqli_web.py --web --port 8080
```

### Custom Host
```bash
python autosqli_web.py --web --host 127.0.0.1 --port 5000
```

---

## 📖 How to Use

### 1. Access Dashboard
Open your browser and navigate to:
```
http://localhost:5000
```

### 2. Upload Dorks
- **Option A**: Click the upload area and select a `dorks.txt` file
- **Option B**: Paste dorks directly in the text area

Example dorks:
```
inurl:product.php?id=
inurl:news.php?id=
inurl:article.php?id=
inurl:page.php?id=
```

### 3. Start Automated Scan
Click the **"🚀 Start Automated Scan"** button

The tool will automatically:
1. ✅ Load dorks from file/text
2. 🔍 Scrape links from search engines
3. 🎯 Filter vulnerable URL patterns
4. 🧪 Test for SQL injection vulnerabilities
5. 💾 Dump databases using SQLMap

### 4. Monitor Progress
- **Live Progress Log**: Real-time updates of scanning progress
- **Vulnerable URLs**: List of discovered SQL injection vulnerabilities
- **Database Dumps**: Downloaded database dumps

### 5. Download Results
- Vulnerable URLs are saved to `vuln_links.txt`
- Database dumps are saved in the `dumps/` directory
- Logs are saved to `autosqli.log`

---

## 📁 File Structure

```
autosqli_web.py          # Main application file
requirements.txt         # Python dependencies
dorks.txt               # Your dorks file (upload this)
vuln_links.txt          # Found vulnerable URLs
autosqli.log            # Application logs
autosqli_state.pkl      # Resume state (auto-saved)
dumps/                  # Database dumps directory
  ├── <hash1>/          # SQLMap output for URL 1
  ├── <hash2>/          # SQLMap output for URL 2
  └── ...
```

---

## 🔧 Features

### Core Features
- ✅ **Dork Processing**: Load and process Google dorks
- ✅ **Link Scraping**: Scrape links from DuckDuckGo
- ✅ **Vulnerability Testing**: Test URLs for SQL injection
- ✅ **WAF Detection**: Detect Web Application Firewalls
- ✅ **Database Dumping**: Automated SQLMap integration
- ✅ **Real-time Updates**: Live progress via SocketIO
- ✅ **Resume Support**: Auto-save and resume scans
- ✅ **Web Dashboard**: Beautiful ASCII-art themed UI

### Security Features
- 🛡️ WAF Detection (Cloudflare, AWS WAF, Akamai, etc.)
- 🔍 Error-based SQLi detection
- 🎯 Content-based SQLi detection
- 📊 Multiple payload testing
- 🔄 Automatic retry on failures

---

## ⚠️ Important Notes

### Legal Disclaimer
**This tool is for EDUCATIONAL and AUTHORIZED TESTING ONLY.**

- ✅ Only test systems you own or have explicit permission to test
- ❌ Unauthorized testing is ILLEGAL and unethical
- ⚖️ You are responsible for your actions
- 🎓 Use for learning cybersecurity concepts only

### Ethical Usage
- Always obtain written permission before testing
- Respect rate limits and server resources
- Report vulnerabilities responsibly
- Follow responsible disclosure practices

### Limitations
- Search engine rate limiting may affect results
- Some WAFs may block automated testing
- SQLMap requires proper configuration for best results
- Network connectivity affects scanning speed

---

## 🐛 Troubleshooting

### Issue: "SQLMap not found"
**Solution**: Install SQLMap
```bash
pip install sqlmap-python
# or
sudo apt-get install sqlmap
```

### Issue: "Port already in use"
**Solution**: Use a different port
```bash
python autosqli_web.py --web --port 8080
```

### Issue: "Connection refused"
**Solution**: Check firewall settings and ensure the port is open
```bash
# Linux
sudo ufw allow 5000
```

### Issue: "No vulnerabilities found"
**Solution**: 
- Try different dorks
- Increase search results limit
- Check network connectivity
- Verify target URLs are accessible

### Issue: "Import errors"
**Solution**: Reinstall dependencies
```bash
pip install --upgrade -r requirements.txt
```

---

## 📚 Advanced Usage

### Custom Dorks File
Create a `dorks.txt` file with one dork per line:
```
inurl:product.php?id=
inurl:news.php?id=
inurl:article.php?id=
site:example.com inurl:page.php?id=
```

### Resume Interrupted Scan
The tool automatically saves progress to `autosqli_state.pkl`. If a scan is interrupted, the state is preserved for future reference.

### Analyze Results
```bash
# View vulnerable URLs
cat vuln_links.txt

# View logs
tail -f autosqli.log

# Browse dumps
ls -la dumps/
```

---

## 🔬 Technical Details

### Architecture
- **Flask**: Web framework
- **SocketIO**: Real-time communication
- **CloudScraper**: Bypass Cloudflare protection
- **BeautifulSoup**: HTML parsing
- **SQLMap**: SQL injection exploitation
- **Async I/O**: Concurrent operations

### Workflow
1. **Dork Processing**: Parse and validate dorks
2. **Link Scraping**: Query search engines and extract URLs
3. **Pattern Filtering**: Identify URLs with SQL-injectable parameters
4. **Vulnerability Testing**: Send payloads and analyze responses
5. **WAF Detection**: Identify security mechanisms
6. **Database Dumping**: Execute SQLMap for confirmed vulnerabilities
7. **Result Storage**: Save findings and dumps

---

## 📞 Support

For issues, questions, or contributions:
- Check the logs: `autosqli.log`
- Review the code: `autosqli_web.py`
- Ensure all dependencies are installed
- Verify SQLMap is working: `sqlmap --version`

---

## 📜 License

This tool is provided for educational purposes only. Use responsibly and ethically.

**Remember**: With great power comes great responsibility. 🕷️

---

## 🙏 Credits

Inspired by the original AutoSQLi project and various cybersecurity research tools.

**Educational Cybersecurity Research Tool**
**स्वचालित SQL इंजेक्शन परीक्षण - केवल अधिकृत परीक्षण के लिए**

---

**Happy Ethical Hacking! 🔒🛡️**
