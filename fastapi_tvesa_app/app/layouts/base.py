"""Base HTML layout template."""

from html import escape
from datetime import datetime


APP_NAME = "Tvesa Dashboard"
APP_VERSION = "1.0.0"


def base_layout(
    title: str,
    content: str,
    meta_description: str = "Modern Tvesa SaaS Dashboard",
    canonical_url: str = "",
    extra_css: str = "",
    extra_js: str = "",
    body_class: str = "",
    lang: str = "en",
    page_type: str = "website",
    og_image: str = "/static/images/og-image.png",
    theme_color: str = "#0f172a",
    preload_fonts: bool = True,
) -> str:
    """
    Modern SSR base layout for TVESA/FastAPI applications.
    """

    escaped_title = escape(title)
    escaped_description = escape(meta_description)

    canonical = (
        f'<link rel="canonical" href="{canonical_url}">'
        if canonical_url
        else ""
    )

    font_preload = """
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    """ if preload_fonts else ""

    current_year = datetime.now().year

    return f"""<!DOCTYPE html>
<html lang="{lang}" data-theme="dark">
<head>
    <!-- Basic -->
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <!-- SEO -->
    <title>{escaped_title} | {APP_NAME}</title>
    <meta name="description" content="{escaped_description}">
    <meta name="robots" content="index, follow">

    <!-- Theme -->
    <meta name="theme-color" content="{theme_color}">

    <!-- Open Graph -->
    <meta property="og:type" content="{page_type}">
    <meta property="og:title" content="{escaped_title}">
    <meta property="og:description" content="{escaped_description}">
    <meta property="og:image" content="{og_image}">
    <meta property="og:site_name" content="{APP_NAME}">

    <!-- Twitter -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{escaped_title}">
    <meta name="twitter:description" content="{escaped_description}">
    <meta name="twitter:image" content="{og_image}">

    <!-- Canonical -->
    {canonical}

    <!-- Favicon -->
    <link rel="icon" href="/static/favicon.ico">
    <link rel="apple-touch-icon" href="/static/apple-touch-icon.png">

    <!-- Fonts -->
    {font_preload}

    <!-- CSS -->
    <link rel="stylesheet" href="/static/css/base.css?v={APP_VERSION}">
    <link rel="stylesheet" href="/static/css/responsive.css?v={APP_VERSION}">
    {extra_css}

    <!-- Prevent flash -->
    <script>
        document.documentElement.classList.add('js');
    </script>
</head>

<body class="{body_class}">
    
    <!-- App -->
    <div id="app">
        {content}
    </div>

    <!-- Global Config -->
    <script>
        window.APP_CONFIG = {{
            appName: "{APP_NAME}",
            version: "{APP_VERSION}",
            theme: "dark"
        }};
    </script>

    <!-- Core Scripts -->
    <script src="/static/js/hydration.js?v={APP_VERSION}" defer></script>

    <!-- Extra Scripts -->
    {extra_js}

    <!-- Footer Debug -->
    <script>
        console.log(
            "%c{APP_NAME} v{APP_VERSION}",
            "color:#4f46e5;font-weight:bold;"
        );
    </script>

</body>
</html>
"""


def render_page_title(
    title: str,
    subtitle: str = "",
    actions: str = "",
) -> str:
    """
    Render page header section.
    """

    subtitle_html = (
        f'<p class="page-subtitle">{escape(subtitle)}</p>'
        if subtitle else ""
    )

    return f"""
    <section class="page-header">
        <div class="page-header-content">
            <div>
                <h1 class="page-title">{escape(title)}</h1>
                {subtitle_html}
            </div>

            <div class="page-actions">
                {actions}
            </div>
        </div>
    </section>
    """


def render_alert(
    message: str,
    alert_type: str = "info",
    dismissible: bool = True,
) -> str:
    """
    Render modern alert component.
    """

    dismiss_button = """
    <button class="alert-close" onclick="this.parentElement.remove()">
        ×
    </button>
    """ if dismissible else ""

    return f"""
    <div class="alert alert-{alert_type}">
        <div class="alert-content">
            {escape(message)}
        </div>

        {dismiss_button}
    </div>
    """


def render_breadcrumbs(items: list[dict]) -> str:
    """
    Render breadcrumb navigation.
    """

    breadcrumb_items = []

    for index, item in enumerate(items):
        is_last = index == len(items) - 1

        if is_last:
            breadcrumb_items.append(
                f'''
                <li class="breadcrumb-item active">
                    <span>{escape(item["label"])}</span>
                </li>
                '''
            )
        else:
            breadcrumb_items.append(
                f'''
                <li class="breadcrumb-item">
                    <a href="{item["url"]}">
                        {escape(item["label"])}
                    </a>
                </li>
                '''
            )

    return f"""
    <nav class="breadcrumbs" aria-label="Breadcrumb">
        <ol>
            {''.join(breadcrumb_items)}
        </ol>
    </nav>
    """