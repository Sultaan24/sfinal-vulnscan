import requests

SECURITY_HEADERS = [
    "Content-Security-Policy",
    "X-Frame-Options",
    "Strict-Transport-Security",
    "X-Content-Type-Options",
]

def check_headers(url):

    try:

        response = requests.get(url, timeout=10)

        headers = response.headers

        present_headers = []
        missing_headers = []

        score = 0

        for header in SECURITY_HEADERS:

            if header in headers:
                present_headers.append(header)
                score += 10

            else:
                missing_headers.append(header)
                score -= 5

        return {

            "score": score,

            "present_headers": present_headers,

            "missing_headers": missing_headers,

            "headers": dict(headers)
        }

    except Exception as e:

        return {

            "score": -10,

            "present_headers": [],

            "missing_headers": SECURITY_HEADERS,

            "headers": {},

            "error": str(e)
        }
