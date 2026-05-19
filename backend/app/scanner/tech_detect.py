import requests
from bs4 import BeautifulSoup


def detect_technology(url):

    try:

        response = requests.get(url, timeout=10)

        headers = response.headers

        html = response.text.lower()

        soup = BeautifulSoup(response.text, "html.parser")

        technologies = []

        cms = "Unknown"

        framework = "Unknown"

        version = "Unknown"

        server = headers.get("Server", "Unknown")

        # CMS DETECTION

        generator = soup.find(
            "meta",
            attrs={"name": "generator"}
        )

        if generator:

            cms = generator.get(
                "content",
                "Unknown"
            )

        # REACT

        if "react" in html:
            technologies.append("React")

        # WORDPRESS

        if "wp-content" in html:
            technologies.append("WordPress")
            cms = "WordPress"

        # BOOTSTRAP

        if "bootstrap" in html:
            technologies.append("Bootstrap")

        # JQUERY

        if "jquery" in html:
            technologies.append("jQuery")

        # PHP

        powered_by = headers.get(
            "X-Powered-By",
            ""
        )

        if "php" in powered_by.lower():

            technologies.append("PHP")

            framework = powered_by

        # CLOUDFLARE

        if headers.get("CF-RAY"):

            technologies.append("Cloudflare")

        # NGINX

        if "nginx" in server.lower():

            technologies.append("Nginx")

        # APACHE

        if "apache" in server.lower():

            technologies.append("Apache")

        return {

            "cms": cms,

            "version": version,

            "framework": framework,

            "server": server,

            "technologies": technologies
        }

    except Exception as e:

        return {

            "cms": "Unknown",

            "version": "Unknown",

            "framework": "Unknown",

            "server": "Unknown",

            "technologies": [],

            "error": str(e)
        }
