import ssl
import socket
from urllib.parse import urlparse
from datetime import datetime


def scan_ssl(url):

    try:

        parsed_url = urlparse(url)
        hostname = parsed_url.hostname

        context = ssl.create_default_context()

        with socket.create_connection((hostname, 443), timeout=10) as sock:

            with context.wrap_socket(sock, server_hostname=hostname) as ssock:

                cert = ssock.getpeercert()

                issuer = dict(x[0] for x in cert['issuer'])

                issued_by = issuer.get('organizationName', 'Unknown')

                expiry_date = cert['notAfter']

                expiry_datetime = datetime.strptime(
                    expiry_date,
                    '%b %d %H:%M:%S %Y %Z'
                )

                days_remaining = (expiry_datetime - datetime.utcnow()).days

                cipher = ssock.cipher()

                ssl_info = {
                    "valid": True,
                    "issued_by": issued_by,
                    "expiry_date": expiry_date,
                    "days_remaining": days_remaining,
                    "cipher": cipher[0]
                }

                return ssl_info

    except Exception as e:

        return {
            "valid": False,
            "error": str(e)
        }
