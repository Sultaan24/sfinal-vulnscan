from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet

from reportlab.lib.pagesizes import letter

from datetime import datetime


def generate_pdf_report(data, filename):

    doc = SimpleDocTemplate(
        filename,
        pagesize=letter
    )

    styles = getSampleStyleSheet()

    elements = []

    title = Paragraph(
        "VulnScan Lite Security Report",
        styles["Title"]
    )

    elements.append(title)

    elements.append(
        Spacer(1, 20)
    )

    url = Paragraph(
        f"<b>Target URL:</b> {data.get('url')}",
        styles["BodyText"]
    )

    elements.append(url)

    score = Paragraph(
        f"<b>Security Score:</b> {data.get('score')}",
        styles["BodyText"]
    )

    elements.append(score)

    scan_time = Paragraph(
        f"<b>Generated:</b> {datetime.now()}",
        styles["BodyText"]
    )

    elements.append(scan_time)

    elements.append(
        Spacer(1, 20)
    )

    findings_title = Paragraph(
        "Security Findings",
        styles["Heading2"]
    )

    elements.append(findings_title)

    results = data.get(
        "results",
        []
    )

    for item in results:

        finding = Paragraph(
            f"""
            <b>{item.get('message')}</b><br/>
            Fix: {item.get('fix')}
            """,
            styles["BodyText"]
        )

        elements.append(finding)

        elements.append(
            Spacer(1, 10)
        )

    ssl_title = Paragraph(
        "SSL Information",
        styles["Heading2"]
    )

    elements.append(ssl_title)

    ssl = data.get(
        "ssl",
        {}
    )

    ssl_info = Paragraph(
        f"""
        Status: {ssl.get('status')}<br/>
        Issuer: {ssl.get('issuer')}<br/>
        Days Left: {ssl.get('days_left')}<br/>
        Expiry: {ssl.get('expiry')}
        """,
        styles["BodyText"]
    )

    elements.append(ssl_info)

    elements.append(
        Spacer(1, 20)
    )

    cms_title = Paragraph(
        "CMS Detection",
        styles["Heading2"]
    )

    elements.append(cms_title)

    cms = data.get(
        "cms",
        {}
    )

    cms_info = Paragraph(
        f"""
        Name: {cms.get('name')}<br/>
        Version: {cms.get('version')}
        """,
        styles["BodyText"]
    )

    elements.append(cms_info)

    doc.build(elements)
