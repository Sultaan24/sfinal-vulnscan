import requests
from bs4 import BeautifulSoup


def detect_cms(url):

    try:

        response = requests.get(url, timeout=10)

        html = response.text

        soup = BeautifulSoup(html, "html.parser")

        headers = response.headers

        cms_info = {
            "cms": "Unknown",
            "version": "Unknown",
            "detected": False
        }

        # WordPress Detection
        generator = soup.find("meta", attrs={"name": "generator"})

        if generator:

            content = generator.get("content", "").lower()

            if "wordpress" in content:

                cms_info["cms"] = "WordPress"
                cms_info["version"] = content
                cms_info["detected"] = True

                return cms_info

            elif "drupal" in content:

                cms_info["cms"] = "Drupal"
                cms_info["version"] = content
                cms_info["detected"] = True

                return cms_info

            elif "joomla" in content:

                cms_info["cms"] = "Joomla"
                cms_info["version"] = content
                cms_info["detected"] = True

                return cms_info

        # Header Detection
        powered_by = headers.get("X-Powered-By", "").lower()

        if "wordpress" in powered_by:

            cms_info["cms"] = "WordPress"
            cms_info["detected"] = True

        elif "drupal" in powered_by:

            cms_info["cms"] = "Drupal"
            cms_info["detected"] = True

        elif "joomla" in powered_by:

            cms_info["cms"] = "Joomla"
            cms_info["detected"] = True

        return cms_info

    except Exception as e:

        return {
            "error": str(e)
        }

