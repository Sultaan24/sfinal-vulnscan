from app.scanner.header_scanner import scan_headers
from app.scanner.ssl_scanner import scan_ssl
from app.scanner.cms_detector import detect_cms


def calculate_grade(score):

    if score >= 90:
        return "A+"

    elif score >= 80:
        return "A"

    elif score >= 70:
        return "B+"

    elif score >= 60:
        return "B"

    elif score >= 50:
        return "C"

    else:
        return "Poor"


def run_full_scan(url):

    header_results = scan_headers(url)

    ssl_results = scan_ssl(url)

    cms_results = detect_cms(url)

    total_score = 0

    # Header Score
    total_score += header_results.get("score", 0)

    # SSL Score
    if ssl_results.get("valid"):

        total_score += 30

    # CMS Score
    if cms_results.get("detected"):

        total_score += 10

    # Prevent score > 100
    total_score = min(total_score, 100)

    grade = calculate_grade(total_score)

    final_report = {
        "url": url,
        "score": total_score,
        "grade": grade,
        "headers": header_results,
        "ssl": ssl_results,
        "cms": cms_results
    }

    return final_report
