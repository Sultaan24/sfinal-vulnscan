import socket
import ssl
from datetime import datetime

def check_ssl(hostname):

    context = ssl.create_default_context()

    try:

        with socket.create_connection((hostname, 443)) as sock:

            with context.wrap_socket(
                sock,
                server_hostname=hostname
            ) as ssock:

                cert = ssock.getpeercert()

                expiry = cert["notAfter"]

                expiry_date = datetime.strptime(
                    expiry,
                    "%b %d %H:%M:%S %Y %Z"
                )

                days_left = (
                    expiry_date - datetime.utcnow()
                ).days

                return {
                    "status": "Valid SSL",
                    "issuer": dict(
                        x[0] for x in cert["issuer"]
                    ).get("organizationName", "Unknown"),
                    "days_left": days_left,
                    "cipher": ssock.cipher()[0],
                    "tls_version": ssock.version()
                }

    except Exception as e:

        return {
            "status": "Invalid SSL",
            "error": str(e)
        }
