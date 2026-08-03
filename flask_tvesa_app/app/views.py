from tvesa import Component, ElementNode, TextNode
from . import app, tvesa
from .templates import layout


def fetch_mock_dashboard_data():
    return {
        "metrics": [
            {"label": "Revenue", "value": "$84.2k", "tone": "#6366f1", "background": "linear-gradient(135deg, #eef2ff, #f8fafc)"},
            {"label": "Growth", "value": "+18.4%", "tone": "#0f766e", "background": "linear-gradient(135deg, #ecfeff, #f8fafc)"},
            {"label": "Active users", "value": "1,248", "tone": "#b45309", "background": "linear-gradient(135deg, #fef3c7, #f8fafc)"},
        ],
        "activity": [
            {"title": "New lead", "detail": "A new onboarding request came in 5 minutes ago"},
            {"title": "Deployment complete", "detail": "Version 2.3 shipped successfully"},
            {"title": "Support queue", "detail": "12 tickets were updated in the last hour"},
        ],
        "alerts": [
            "Improve onboarding flow",
            "Review customer retention",
            "Ship the next feature",
        ],
    }


class HomePage(Component):
    def render(self):
        content = ElementNode(
            "div",
            attributes={"style": "display: grid; gap: 16px;"},
            children=[
                ElementNode(
                    "div",
                    attributes={"style": "display: grid; grid-template-columns: 1.4fr 0.9fr; gap: 16px;"},
                    children=[
                        ElementNode(
                            "div",
                            attributes={"class": "app-card", "style": "background: var(--card-bg); border: 1px solid var(--border-color); color: var(--text-color);"},
                            children=[
                                ElementNode("h2", attributes={"style": "margin: 0 0 10px 0; font-size: 24px;"}, children=[TextNode("Welcome back")]),
                                ElementNode("p", attributes={"style": "margin: 0 0 16px 0; font-size: 16px; line-height: 1.6; color: var(--muted-color);"}, children=[TextNode("The dashboard is now the primary experience, with data pulled from a mock API layer and rendered in a polished product UI.")]),
                                ElementNode("div", attributes={"style": "display: flex; gap: 10px; flex-wrap: wrap; margin-top: 12px;"}, children=[
                                    ElementNode("span", attributes={"class": "app-pill"}, children=[TextNode("Mock API data")]),
                                    ElementNode("span", attributes={"class": "app-pill"}, children=[TextNode("Live-looking UI")]),
                                    ElementNode("span", attributes={"class": "app-pill"}, children=[TextNode("Reusable components")]),
                                ]),
                            ],
                        ),
                        ElementNode(
                            "div",
                            attributes={"class": "app-card", "style": "background: var(--card-bg); border: 1px solid var(--border-color); color: var(--text-color);"},
                            children=[
                                ElementNode("h3", attributes={"style": "margin: 0 0 10px 0; font-size: 18px;"}, children=[TextNode("Quick actions")]),
                                ElementNode("div", attributes={"style": "display: grid; gap: 10px;"}, children=[
                                    ElementNode("div", attributes={"style": "padding: 10px 12px; border-radius: 10px; background: rgba(79, 70, 229, 0.16);"}, children=[TextNode("• Open campaign review")]),
                                    ElementNode("div", attributes={"style": "padding: 10px 12px; border-radius: 10px; background: rgba(16, 185, 129, 0.16);"}, children=[TextNode("• Sync onboarding flow")]),
                                ]),
                            ],
                        ),
                    ],
                ),
                ElementNode(
                    "div",
                    attributes={"class": "app-card", "style": "background: var(--card-bg); border: 1px solid var(--border-color); color: var(--text-color);"},
                    children=[
                        ElementNode("h3", attributes={"style": "margin: 0 0 10px 0; font-size: 18px;"}, children=[TextNode("Search insights")]),
                        ElementNode("input", attributes={"class": "app-input", "type": "text", "placeholder": "Search insights"}, children=[]),
                        ElementNode("div", attributes={"style": "display: flex; gap: 10px; flex-wrap: wrap; margin-top: 12px;"}, children=[
                            ElementNode("span", attributes={"class": "app-pill"}, children=[TextNode("Forecast +8%")]),
                            ElementNode("span", attributes={"class": "app-pill"}, children=[TextNode("Engagement rising")]),
                        ]),
                    ],
                ),
            ],
        )
        return layout("Flask + Tvesa", content)


class DashboardPage(Component):
    def render(self):
        data = fetch_mock_dashboard_data()
        metrics = data["metrics"]
        activity = data["activity"]
        alerts = data["alerts"]
        records = [
            {"name": "Ava Chen", "status": "Signed", "amount": "$3,200"},
            {"name": "Liam Ortiz", "status": "Pending", "amount": "$1,080"},
            {"name": "Sofia Patel", "status": "Reviewed", "amount": "$4,950"},
        ]

        metric_cards = [
            ElementNode(
                "div",
                attributes={"class": "app-card", "style": f"background: {item['background']}; border: 1px solid var(--border-color); color: var(--text-color);"},
                children=[
                    ElementNode("div", attributes={"style": f"font-size: 12px; text-transform: uppercase; letter-spacing: 0.08em; color: {item['tone']}; font-weight: 700;"}, children=[TextNode(item["label"])]),
                    ElementNode("div", attributes={"style": "font-size: 24px; font-weight: 700; margin-top: 6px;"}, children=[TextNode(item["value"])]),
                ],
            )
            for item in metrics
        ]

        activity_rows = [
            ElementNode(
                "div",
                attributes={"style": "padding: 10px 12px; border-radius: 12px; background: rgba(255,255,255,0.08);"},
                children=[
                    ElementNode("strong", children=[TextNode(item["title"])]),
                    ElementNode("div", attributes={"style": "margin-top: 4px; color: var(--muted-color);"}, children=[TextNode(item["detail"])]),
                ],
            )
            for item in activity
        ]

        alert_items = [
            ElementNode("div", attributes={"style": "padding: 10px 0; color: var(--muted-color);"}, children=[TextNode(f"• {item}")])
            for item in alerts
        ]

        record_rows = [
            ElementNode(
                "tr",
                children=[
                    ElementNode("td", attributes={"style": "padding: 10px 12px; border-bottom: 1px solid rgba(148, 163, 184, 0.2); color: var(--text-color);"}, children=[TextNode(item["name"])]),
                    ElementNode("td", attributes={"style": "padding: 10px 12px; border-bottom: 1px solid rgba(148, 163, 184, 0.2); color: var(--muted-color);"}, children=[TextNode(item["status"])]),
                    ElementNode("td", attributes={"style": "padding: 10px 12px; border-bottom: 1px solid rgba(148, 163, 184, 0.2); color: var(--text-color); font-weight: 600;"}, children=[TextNode(item["amount"])]),
                ],
            )
            for item in records
        ]

        content = ElementNode(
            "div",
            attributes={"style": "display: grid; gap: 16px;"},
            children=[
                ElementNode("h2", attributes={"style": "margin: 0 0 10px 0; font-size: 24px;"}, children=[TextNode("Welcome back")]),
                ElementNode("p", attributes={"style": "margin: 0 0 16px 0; color: var(--muted-color); line-height: 1.6;"}, children=[TextNode("The dashboard is now the primary experience, with mock activity, recent records, and a polished product UI.")]),
                ElementNode("div", attributes={"style": "display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 14px; margin-bottom: 4px;"}, children=metric_cards),
                ElementNode(
                    "div",
                    attributes={"style": "display: grid; grid-template-columns: 1.7fr 1fr; gap: 16px; align-items: start;"},
                    children=[
                        ElementNode(
                            "div",
                            attributes={"style": "display: grid; gap: 16px;"},
                            children=[
                                ElementNode(
                                    "div",
                                    attributes={"class": "app-card", "style": "background: var(--card-bg); border: 1px solid var(--border-color); color: var(--text-color);"},
                                    children=[
                                        ElementNode("h3", attributes={"style": "margin: 0 0 10px 0; font-size: 18px;"}, children=[TextNode("Recent activity")]),
                                        ElementNode("div", attributes={"style": "display: grid; gap: 10px;"}, children=activity_rows),
                                    ],
                                ),
                                ElementNode(
                                    "div",
                                    attributes={"class": "app-card", "style": "background: var(--card-bg); border: 1px solid var(--border-color); color: var(--text-color);"},
                                    children=[
                                        ElementNode("h3", attributes={"style": "margin: 0 0 10px 0; font-size: 18px;"}, children=[TextNode("Performance trend")]),
                                        ElementNode("div", attributes={"style": "height: 120px; display: flex; align-items: flex-end; gap: 8px; margin-top: 8px;"}, children=[
                                            ElementNode("div", attributes={"style": "flex: 1; height: 45%; border-radius: 8px 8px 0 0; background: #818cf8;"}, children=[]),
                                            ElementNode("div", attributes={"style": "flex: 1; height: 72%; border-radius: 8px 8px 0 0; background: #34d399;"}, children=[]),
                                            ElementNode("div", attributes={"style": "flex: 1; height: 60%; border-radius: 8px 8px 0 0; background: #f59e0b;"}, children=[]),
                                            ElementNode("div", attributes={"style": "flex: 1; height: 90%; border-radius: 8px 8px 0 0; background: #f472b6;"}, children=[]),
                                            ElementNode("div", attributes={"style": "flex: 1; height: 100%; border-radius: 8px 8px 0 0; background: #a78bfa;"}, children=[]),
                                        ]),
                                    ],
                                ),
                            ],
                        ),
                        ElementNode(
                            "div",
                            attributes={"class": "app-card", "style": "background: var(--card-bg); border: 1px solid var(--border-color); color: var(--text-color);"},
                            children=[
                                ElementNode("h3", attributes={"style": "margin: 0 0 10px 0; font-size: 18px;"}, children=[TextNode("Focus")]),
                                *alert_items,
                                ElementNode("div", attributes={"style": "margin-top: 16px; padding: 12px; border-radius: 12px; background: rgba(79, 70, 229, 0.14); text-align: center; font-weight: 600;"}, children=[TextNode("Quick action: Sync now")]),
                            ],
                        ),
                    ],
                ),
            ],
        )
        return layout("Dashboard", content)


class AboutPage(Component):
    def render(self):
        content = ElementNode(
            "div",
            attributes={"class": "app-card", "style": "background: var(--card-bg); border: 1px solid var(--border-color); color: var(--text-color);"},
            children=[
                ElementNode("h2", attributes={"style": "margin: 0 0 10px 0; font-size: 24px;"}, children=[TextNode("About")]),
                ElementNode("p", attributes={"style": "margin: 0 0 14px 0; color: var(--muted-color); line-height: 1.7;"}, children=[TextNode("This sample app shows how to compose reusable Tvesa components in Flask while keeping the experience modern and maintainable.")]),
                ElementNode("div", attributes={"style": "padding: 12px 14px; border-radius: 12px; background: rgba(79, 70, 229, 0.12);"}, children=[ElementNode("strong", children=[TextNode("Built for experimentation")]), ElementNode("p", attributes={"style": "margin: 8px 0 0 0; color: var(--muted-color);"}, children=[TextNode("Use these views as a foundation for your own product UI.")])]),
            ],
        )
        return layout("About", content)


@app.route("/")
def home():
    return tvesa.render(HomePage)


@app.route("/dashboard")
def dashboard():
    return tvesa.render(DashboardPage)


@app.route("/about")
def about():
    return tvesa.render(AboutPage)
