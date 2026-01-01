# AutoSQLi Web - Automated SQL Injection Testing Framework

🔒 **Educational Cybersecurity Research Tool for Authorized Testing Only**

स्वचालित SQL इंजेक्शन परीक्षण फ्रेमवर्क - केवल अधिकृत परीक्षण के लिए

---

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Application
```bash
python autosqli_web.py --web
```

### 3. Open Browser
Navigate to: `http://localhost:5000`

---

## 📋 Features

✅ **Automated Workflow**: Upload dorks → Scrape links → Test vulnerabilities → Dump databases  
✅ **Real-time Dashboard**: Live progress updates via SocketIO  
✅ **WAF Detection**: Identify Cloudflare, AWS WAF, Akamai, and more  
✅ **SQLMap Integration**: Automated database dumping  
✅ **Resume Support**: Auto-save and resume interrupted scans  
✅ **Beautiful UI**: ASCII-art themed cybersecurity dashboard  

---

## 📖 Documentation

See [SETUP.md](SETUP.md) for detailed installation and usage instructions.

---

## ⚠️ Legal Disclaimer

**FOR EDUCATIONAL AND AUTHORIZED TESTING ONLY**

- ✅ Only test systems you own or have explicit permission to test
- ❌ Unauthorized testing is ILLEGAL and unethical
- ⚖️ You are responsible for your actions
- 🎓 Use for learning cybersecurity concepts only

---

## 🛠️ Technical Stack

- **Flask**: Web framework
- **SocketIO**: Real-time communication
- **CloudScraper**: Bypass Cloudflare protection
- **BeautifulSoup**: HTML parsing
- **SQLMap**: SQL injection exploitation
- **Colorama**: Terminal colors

---

## 📁 Project Structure

```
autosqli_web.py          # Main application (1423 lines)
requirements.txt         # Python dependencies
SETUP.md                 # Detailed setup guide
dorks.txt               # Sample dorks file
vuln_links.txt          # Found vulnerable URLs (generated)
autosqli.log            # Application logs (generated)
dumps/                  # Database dumps (generated)
```

---

## 🎯 Usage Example

1. **Upload Dorks**: Provide a dorks.txt file or paste dorks directly
2. **Start Scan**: Click "Start Automated Scan" button
3. **Monitor Progress**: Watch real-time updates in the dashboard
4. **Review Results**: Check vulnerable URLs and database dumps
5. **Download Data**: Access dumps from the web interface

---

## 🔬 How It Works

1. **Dork Processing**: Parse and validate Google dorks
2. **Link Scraping**: Query DuckDuckGo and extract URLs
3. **Pattern Filtering**: Identify URLs with SQL-injectable parameters
4. **Vulnerability Testing**: Send payloads and analyze responses
5. **WAF Detection**: Identify security mechanisms
6. **Database Dumping**: Execute SQLMap for confirmed vulnerabilities

---

## 📞 Support

For issues or questions:
- Check logs: `autosqli.log`
- Review setup guide: `SETUP.md`
- Verify dependencies: `pip install -r requirements.txt`

---

## 📜 License

Educational purposes only. Use responsibly and ethically.

**Remember**: With great power comes great responsibility. 🕷️

---

**Happy Ethical Hacking! 🔒🛡️**
