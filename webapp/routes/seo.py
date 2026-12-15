from flask import Response, current_app, render_template, url_for
from werkzeug.routing import BuildError

from data.data_processing.units import real_units
from webapp.i18n import LANG_CODES

from . import routes_bp


@routes_bp.route("/robots.txt")
def robots_txt():
    content = (
        "User-agent: *\n"
        "Disallow: /lang/\n"
        "Disallow: /check/\n"
        "Disallow: /feedback/\n"
        "Disallow: /reset/\n"
        "Disallow: /api/\n"
        "Disallow: /bookmark/\n"
        "Disallow: /set-feedback-toggle\n"
        "Disallow: /get-feedback-toggle\n"
        "Sitemap: https://www.sieversstudyhall.com/sitemap.xml\n"
    )
    return Response(content, mimetype="text/plain")


@routes_bp.route("/sitemap.xml")
def sitemap():
    pages = []

    def add(endpoint: str):
        try:
            base_url = url_for(endpoint, _external=True)
        except BuildError:
            current_app.logger.warning(
                f"Could not build sitemap URL for endpoint: {endpoint}"
            )
            return

        alternates = [
            {
                "hreflang": code,
                "href": base_url if code == "en" else f"{base_url}?lang={code}",
            }
            for code in LANG_CODES
        ]
        alternates.append({"hreflang": "x-default", "href": base_url})

        for code in LANG_CODES:
            pages.append({
                "loc": base_url if code == "en" else f"{base_url}?lang={code}",
                "alternates": alternates,
            })

    add("routes.home")
    add("routes.about")
    add("routes.resources")

    for unit in real_units:
        add(f"routes.dynamic_route_{unit}")

    sitemap_xml = render_template("sitemap_template.xml", pages=pages)
    return Response(sitemap_xml, mimetype="application/xml")
