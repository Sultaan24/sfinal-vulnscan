REMEDIATION = {

    "Missing HSTS Header": {
        "fix": (
            "Add Strict-Transport-Security "
            "header in Nginx or Apache."
        )
    },

    "Missing CSP Header": {
        "fix": (
            "Configure Content-Security-Policy "
            "header to reduce XSS risks."
        )
    },

    "Clickjacking Risk Found": {
        "fix": (
            "Add X-Frame-Options DENY "
            "or SAMEORIGIN header."
        )
    },

    "Missing X-Content-Type-Options": {
        "fix": (
            "Add X-Content-Type-Options "
            "nosniff header."
        )
    },

    "Missing Referrer-Policy": {
        "fix": (
            "Add Referrer-Policy header "
            "to protect user privacy."
        )
    },

    "Missing Permissions-Policy": {
        "fix": (
            "Add Permissions-Policy header "
            "to restrict browser features."
        )
    }

}
