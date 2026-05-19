from app.workers.celery_app import celery
from bs4 import BeautifulSoup
from app.data.remediation import REMEDIATION

import requests
import ssl
import socket
import json
from urllib.parse import urlparse
from datetime import datetime
from app.database.db import SessionLocal

from app.models.user_model import ScanHistory

@celery.task(bind=True)
def run_scan_task(self, url):

    self.update_state(
        state="PROGRESS",
        meta={
            "step": "Initializing Scan"
        }
    )

    if not url.startswith("http"):
        url = "https://" + url

    try:

        response = requests.get(
            url,
            timeout=10
        )

    except requests.exceptions.Timeout:

        return {
            "results": [
                {
                    "type": "danger",
                    "message": "Website Timeout",
                    "fix": "The target website took too long to respond."
                }
            ],
            "score": 0
        }

    except requests.exceptions.ConnectionError:

        return {
            "results": [
                {
                    "type": "danger",
                    "message": "Connection Failed",
                    "fix": "Website could not be reached."
                }
            ],
            "score": 0
        }

    except requests.exceptions.InvalidURL:

        return {
            "results": [
                {
                    "type": "danger",
                    "message": "Invalid URL",
                    "fix": "Enter a valid website URL."
                }
            ],
            "score": 0
        }

    except Exception:

        return {
            "results": [
                {
                    "type": "danger",
                    "message": "Unexpected Scan Error",
                    "fix": "Try scanning again later."
                }
            ],
            "score": 0
        }

    html = response.text

    soup = BeautifulSoup(html, "html.parser")

    cms_info = {
        "name": "Unknown",
        "version": "Unknown"
    }

    generator = soup.find(
        "meta",
        attrs={"name": "generator"}
    )

    server = response.headers.get("Server", "")

    powered = response.headers.get(
        "X-Powered-By",
        ""
    )

    # WordPress
    if generator and "WordPress" in generator.get("content", ""):

        cms_info["name"] = "WordPress"

        cms_info["version"] = generator.get("content")

    # Drupal
    elif generator and "Drupal" in generator.get("content", ""):

        cms_info["name"] = "Drupal"

        cms_info["version"] = generator.get("content")

    # Joomla
    elif "joomla" in html.lower():

        cms_info["name"] = "Joomla"

    # React
    elif "react" in html.lower():

        cms_info["name"] = "React"

    # Backend Technology
    if powered:

        cms_info["backend"] = powered

    # Web Server
    if server:

        cms_info["server"] = server

    self.update_state(
        state="PROGRESS",
        meta={
            "step": "Checking Security Headers"
        }
    )

    headers = response.headers

    results = []

    score = 100

    # HSTS
    if "Strict-Transport-Security" in headers:

        results.append({
            "type": "success",
            "message": "HSTS Header Enabled"
        })

    else:

        results.append({
            "type": "warning",
            "message": "Missing HSTS Header",
            "fix": REMEDIATION[
                "Missing HSTS Header"
            ]["fix"]
        })

        score -= 30

    # CSP
    if "Content-Security-Policy" in headers:

        results.append({
            "type": "success",
            "message": "Content Security Policy Enabled"
        })

    else:

        results.append({
            "type": "warning",
            "message": "Missing CSP Header",
            "fix": REMEDIATION[
                "Missing CSP Header"
            ]["fix"]
        })

        score -= 30

    # Clickjacking
    if "X-Frame-Options" in headers:

        results.append({
            "type": "success",
            "message": "Clickjacking Protection Enabled"
        })

    else:

        results.append({
            "type": "danger",
            "message": "Clickjacking Risk Found",
            "fix": REMEDIATION[
                "Clickjacking Risk Found"
            ]["fix"]
        })

        score -= 40

    # X-Content-Type-Options
    if "X-Content-Type-Options" in headers:

        results.append({
            "type": "success",
            "message": "X-Content-Type-Options Enabled"
        })

    else:

        results.append({
            "type": "warning",
            "message": "Missing X-Content-Type-Options",
            "fix": REMEDIATION[
                "Missing X-Content-Type-Options"
            ]["fix"]
        })

        score -= 10

    # Referrer-Policy
    if "Referrer-Policy" in headers:

        results.append({
            "type": "success",
            "message": "Referrer Policy Enabled"
        })

    else:

        results.append({
            "type": "warning",
            "message": "Missing Referrer-Policy",
            "fix": REMEDIATION[
                "Missing Referrer-Policy"
            ]["fix"]
        })

        score -= 10

    # Permissions-Policy
    if "Permissions-Policy" in headers:

        results.append({
            "type": "success",
            "message": "Permissions Policy Enabled"
        })

    else:

        results.append({
            "type": "warning",
            "message": "Missing Permissions-Policy",
            "fix": REMEDIATION[
                "Missing Permissions-Policy"
            ]["fix"]
        })

        score -= 10

    self.update_state(
        state="PROGRESS",
        meta={
            "step": "Checking SSL Certificate"
        }
    )

    ssl_info = {
        "status": "Invalid SSL",
        "issuer": "",
        "days_left": "",
        "expiry": ""
    }

    try:

        hostname = urlparse(url).hostname

        context = ssl.create_default_context()

        with socket.create_connection(
            (hostname, 443),
            timeout=5
        ) as sock:

            with context.wrap_socket(
                sock,
                server_hostname=hostname
            ) as secure_sock:

                cert = secure_sock.getpeercert()

                issuer = dict(
                    x[0] for x in cert['issuer']
                )

                expiry = cert['notAfter']

                expiry_date = datetime.strptime(
                    expiry,
                    "%b %d %H:%M:%S %Y %Z"
                )

                days_left = (
                    expiry_date - datetime.utcnow()
                ).days

                ssl_info = {
                    "status": "Valid SSL",
                    "issuer": issuer.get(
                        "organizationName",
                        ""
                    ),
                    "days_left": days_left,
                    "expiry": expiry
                }

    except:
        pass

    self.update_state(
        state="PROGRESS",
        meta={
            "step": "Generating Final Report"
        }
    )

    history = [{
        "url": url,
        "score": score,
        "time": datetime.now().strftime(
            "%d-%m-%Y %H:%M"
        )
    }]

    db = SessionLocal()

    new_scan = ScanHistory(
        username="demo_user",
        url=url,
        score=score,
        results=json.dumps(results)
    )

    db.add(new_scan)

    db.commit()

    db.close()

    return {
        "score": score,
        "results": results,
        "history": history,
        "ssl": ssl_info,
        "cms": cms_info
    }
