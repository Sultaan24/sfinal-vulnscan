from urllib.parse import urlparse

from app.scanner.headers import check_headers
from app.scanner.ssl_check import check_ssl
from app.scanner.tech_detect import detect_technology


def run_scan(url):

    parsed = urlparse(url)

    hostname = parsed.netloc

    # HEADER CHECK
    header_data = check_headers(url)

    # SSL CHECK
    ssl_data = check_ssl(hostname)

    # TECHNOLOGY DETECTION
    tech_data = detect_technology(url)

    # DEFAULT SCORE
    final_score = 100

    # HEADER SCORE
    final_score += header_data.get("score", 0)

    # SSL SCORE
    if ssl_data.get("status") != "Valid SSL":
        final_score -= 20

    # LIMIT SCORE
    final_score = max(0, min(100, final_score))

    # RESULTS
    results = []

    remediation = []

    # HEADER RESULTS
    for key, value in header_data.items():

        if key == "score":
            continue

        if value is True:

            results.append(f"Protected: {key}")

        else:

            results.append(f"Missing Header: {key}")

            remediation.append({
                "issue": key,
                "fix": f"Enable {key} in server configuration."
            })

    # SSL RESULTS
    if ssl_data.get("status") == "Valid SSL":

        results.append("SSL Certificate Valid")

    else:

        results.append("SSL Certificate Invalid")

        remediation.append({
            "issue": "SSL Certificate",
            "fix": "Install a valid HTTPS SSL certificate."
        })

    # TECHNOLOGY RESULTS
    if tech_data.get("cms") != "Unknown":

        results.append(
            f"CMS Detected: {tech_data.get('cms')}"
        )

    if tech_data.get("server") != "Unknown":

        results.append(
            f"Server: {tech_data.get('server')}"
        )

    return {

        "target": url,

        "score": final_score,

        "headers": header_data,

        "ssl": ssl_data,

        "technology": tech_data,

        "results": results,

        "remediation": remediation
    }
