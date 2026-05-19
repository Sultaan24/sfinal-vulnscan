import requests

SECURITY_HEADERS = {
    "Content-Security-Policy": {
        "score": 10,
        "message": "Content Security Policy is enabled."
    },
    "X-Frame-Options": {
        "score": 10,
        "message": "Clickjacking protection enabled."
    },
    "Strict-Transport-Security": {
        "score": 10,
        "message": "HSTS enabled."
    },
    "X-Content-Type-Options": {
        "score": 10,
        "message": "MIME sniffing protection enabled."
    },
    "Referrer-Policy": {
        "score": 10,
        "message": "Referrer policy configured."
    }
}


def scan_headers(url):
    findings = []
    passed = []
    failed = []
    score = 0

    try:
        response = requests.get(url, timeout=10)

        headers = response.headers

        for header, info in SECURITY_HEADERS.items():

            if (
                header in headers or
                (
                    header == "Content-Security-Policy" and
                    "Content-Security-Policy-Report-Only" in headers
                )
            ):

                passed.append({
                    "header": header,
                    "message": info["message"]
                })

                score += info["score"]

            else:

                failed.append({
                    "header": header,
                    "message": f"{header} is missing."
                })

                score = max(score - 10, 0)

        findings = {
            "url": url,
            "score": score,
            "passed": passed,
            "failed": failed,
            "headers": dict(headers)
        }

        return findings

    except requests.exceptions.RequestException as e:
        return {
            "error": str(e)
        }
