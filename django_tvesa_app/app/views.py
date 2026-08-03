from django.http import HttpResponse
from tvesa import Component, ElementNode, TextNode, render


def build_layout(title, content):
    return ElementNode(
        "div",
        attributes={"style": "min-height: 100vh; background: linear-gradient(135deg, #020617 0%, #111827 100%); font-family: 'Segoe UI', Arial, sans-serif; padding: 24px; color: #f8fafc; transition: all 0.2s ease;"},
        children=[
            ElementNode(
                "style",
                children=[TextNode(" :root{color-scheme:dark;} body{margin:0;background:#020617;} .app-card{border:1px solid var(--border-color);border-radius:18px;padding:16px;background:var(--card-bg);box-shadow:0 12px 30px rgba(15,23,42,0.12);} .app-pill{display:inline-flex;align-items:center;gap:8px;border-radius:999px;padding:8px 12px;font-size:13px;font-weight:600;background:var(--pill-bg);color:var(--pill-text);} .app-input{width:100%;padding:10px 12px;border-radius:10px;border:1px solid var(--border-color);background:var(--input-bg);color:var(--text-color);outline:none;} ")],
            ),
            ElementNode(
                "div",
                attributes={"style": "max-width: 1280px; margin: 0 auto; background: #0f172a; border-radius: 24px; box-shadow: 0 20px 45px rgba(2, 6, 23, 0.45); overflow: hidden; border: 1px solid rgba(148, 163, 184, 0.2);"},
                children=[
                    ElementNode(
                        "div",
                        attributes={"style": "background: linear-gradient(90deg, #4f46e5 0%, #7c3aed 100%); color: white; padding: 28px 32px;"},
                        children=[
                            ElementNode(
                                "div",
                                attributes={"style": "display: flex; justify-content: space-between; align-items: center; gap: 16px; flex-wrap: wrap;"},
                                children=[
                                    ElementNode("div", children=[
                                        ElementNode("h1", attributes={"style": "margin: 0 0 8px 0; font-size: 28px;"}, children=[TextNode(title)]),
                                        ElementNode("p", attributes={"style": "margin: 0; opacity: 0.9;"}, children=[TextNode("A Django starter app powered by Tvesa")]),
                                    ]),
                                    ElementNode(
                                        "label",
                                        attributes={"style": "display: inline-flex; align-items: center; gap: 8px; padding: 8px 12px; border-radius: 999px; background: rgba(255,255,255,0.14); cursor: pointer; font-size: 14px; color: #fff;"},
                                        children=[
                                            ElementNode("input", attributes={"id": "theme-toggle", "type": "checkbox", "checked": "checked", "style": "accent-color: #7c3aed;"}, children=[]),
                                            ElementNode("span", attributes={"id": "theme-text"}, children=[TextNode("Dark mode")]),
                                        ],
                                    ),
                                ],
                            ),
                        ],
                    ),
                    ElementNode(
                        "div",
                        attributes={"style": "display: flex; min-height: 640px;"},
                        children=[
                            ElementNode(
                                "aside",
                                attributes={"style": "width: 250px; background: #020617; color: white; padding: 22px 18px; display: flex; flex-direction: column; gap: 10px;"},
                                children=[
                                    ElementNode("div", attributes={"style": "font-size: 12px; text-transform: uppercase; letter-spacing: 0.12em; opacity: 0.7; margin-bottom: 10px;"}, children=[TextNode("Workspace")]),
                                    ElementNode("a", attributes={"href": "/", "style": "text-decoration: none; color: white; font-weight: 600; padding: 10px 12px; border-radius: 10px; background: rgba(255,255,255,0.12);"}, children=[TextNode("Overview")]),
                                    ElementNode("a", attributes={"href": "/dashboard", "style": "text-decoration: none; color: #d1d5db; padding: 10px 12px; border-radius: 10px;"}, children=[TextNode("Dashboard")]),
                                    ElementNode("a", attributes={"href": "/about", "style": "text-decoration: none; color: #d1d5db; padding: 10px 12px; border-radius: 10px;"}, children=[TextNode("About")]),
                                ],
                            ),
                            ElementNode("div", attributes={"style": "flex: 1; padding: 32px; background: #0f172a; color: #f8fafc;"}, children=[content]),
                        ],
                    ),
                ],
            ),
            ElementNode("script", children=[TextNode("(function(){var shell=document.body.firstElementChild;var toggle=document.getElementById('theme-toggle');var themeText=document.getElementById('theme-text');function applyTheme(isDark){var dark={bg:'linear-gradient(135deg, #020617 0%, #111827 100%)', panel:'#0f172a', sidebar:'#020617', content:'#0f172a', text:'#f8fafc', muted:'#cbd5e1', border:'rgba(148, 163, 184, 0.2)', card:'#111827', input:'#111827'};var light={bg:'linear-gradient(135deg, #f8fafc 0%, #eef2ff 100%)', panel:'#ffffff', sidebar:'#f8fafc', content:'#ffffff', text:'#0f172a', muted:'#475569', border:'#e2e8f0', card:'#ffffff', input:'#ffffff'};var theme=isDark?dark:light;var panel=shell.children[1];var sidebar=panel.firstElementChild?panel.firstElementChild.nextElementSibling:null;var content=panel.lastElementChild;var header=panel.firstElementChild;var main=panel.children[1]?panel.children[1].lastElementChild:null;shell.style.background=theme.bg;panel.style.background=theme.panel;panel.style.borderColor=theme.border;header.style.background='linear-gradient(90deg, #4f46e5 0%, #7c3aed 100%)';if(sidebar){sidebar.style.background=theme.sidebar;sidebar.style.color=isDark?'#ffffff':theme.text;}if(main){main.style.background=theme.content;main.style.color=theme.text;}if(content){content.style.background=theme.content;content.style.color=theme.text;}themeText.textContent=isDark?'Dark mode':'Light mode';var cards=document.querySelectorAll('.app-card');for(var i=0;i<cards.length;i++){cards[i].style.background=theme.card;cards[i].style.borderColor=theme.border;cards[i].style.color=theme.text;}var inputs=document.querySelectorAll('.app-input');for(var j=0;j<inputs.length;j++){inputs[j].style.background=theme.input;inputs[j].style.color=theme.text;inputs[j].style.borderColor=theme.border;}};var stored=localStorage.getItem('tvesa-theme');var initial=stored?stored==='light'?false:true:true;toggle.checked=initial;applyTheme(initial);toggle.addEventListener('change',function(){var isDark=toggle.checked;localStorage.setItem('tvesa-theme', isDark?'dark':'light');applyTheme(isDark);});})();")],
            ),
        ],
    )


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
                                ElementNode("p", attributes={"style": "margin: 0 0 16px 0; color: var(--muted-color); line-height: 1.6;"}, children=[TextNode("The Django experience is now a polished dashboard-style starter with a mock-data layout.")]),
                                ElementNode("div", attributes={"style": "display: flex; gap: 10px; flex-wrap: wrap; margin-top: 12px;"}, children=[
                                    ElementNode("span", attributes={"class": "app-pill"}, children=[TextNode("Django + Tvesa")]),
                                    ElementNode("span", attributes={"class": "app-pill"}, children=[TextNode("Dark/light ready")]),
                                ]),
                            ],
                        ),
                        ElementNode(
                            "div",
                            attributes={"class": "app-card", "style": "background: var(--card-bg); border: 1px solid var(--border-color); color: var(--text-color);"},
                            children=[
                                ElementNode("h3", attributes={"style": "margin: 0 0 10px 0; font-size: 18px;"}, children=[TextNode("Quick actions")]),
                                ElementNode("div", attributes={"style": "display: grid; gap: 10px;"}, children=[
                                    ElementNode("div", attributes={"style": "padding: 10px 12px; border-radius: 10px; background: rgba(79, 70, 229, 0.16);"}, children=[TextNode("• Schedule review")]),
                                    ElementNode("div", attributes={"style": "padding: 10px 12px; border-radius: 10px; background: rgba(16, 185, 129, 0.16);"}, children=[TextNode("• Publish release")]),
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
                            ElementNode("span", attributes={"class": "app-pill"}, children=[TextNode("Weekly digest")]),
                            ElementNode("span", attributes={"class": "app-pill"}, children=[TextNode("Team pulse")]),
                        ]),
                    ],
                ),
            ],
        )
        return build_layout("Dashboard", content)


class DashboardPage(Component):
    def render(self):
        content = ElementNode(
            "div",
            attributes={"style": "display: grid; gap: 16px;"},
            children=[
                ElementNode("h2", attributes={"style": "margin: 0 0 10px 0; font-size: 24px;"}, children=[TextNode("Operations overview")]),
                ElementNode("p", attributes={"style": "margin: 0 0 18px 0; color: var(--muted-color); line-height: 1.6;"}, children=[TextNode("A compact dashboard with key metrics, activity, and recent records.")]),
                ElementNode(
                    "div",
                    attributes={"style": "display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 14px; margin-bottom: 18px;"},
                    children=[
                        ElementNode("div", attributes={"class": "app-card", "style": "background: linear-gradient(135deg, #eef2ff, #f8fafc); border: 1px solid #e2e8f0; color: #0f172a;"}, children=[ElementNode("div", attributes={"style": "font-size: 12px; text-transform: uppercase; letter-spacing: 0.08em; color: #6366f1; font-weight: 700;"}, children=[TextNode("Revenue")]), ElementNode("div", attributes={"style": "font-size: 24px; font-weight: 700; margin-top: 6px;"}, children=[TextNode("$84.2k")])]),
                        ElementNode("div", attributes={"class": "app-card", "style": "background: linear-gradient(135deg, #ecfeff, #f8fafc); border: 1px solid #e2e8f0; color: #0f172a;"}, children=[ElementNode("div", attributes={"style": "font-size: 12px; text-transform: uppercase; letter-spacing: 0.08em; color: #0f766e; font-weight: 700;"}, children=[TextNode("Growth")]), ElementNode("div", attributes={"style": "font-size: 24px; font-weight: 700; margin-top: 6px;"}, children=[TextNode("+18.4%")])]),
                        ElementNode("div", attributes={"class": "app-card", "style": "background: linear-gradient(135deg, #fef3c7, #f8fafc); border: 1px solid #e2e8f0; color: #0f172a;"}, children=[ElementNode("div", attributes={"style": "font-size: 12px; text-transform: uppercase; letter-spacing: 0.08em; color: #b45309; font-weight: 700;"}, children=[TextNode("Active users")]), ElementNode("div", attributes={"style": "font-size: 24px; font-weight: 700; margin-top: 6px;"}, children=[TextNode("1,248")])]),
                    ],
                ),
                ElementNode(
                    "div",
                    attributes={"class": "app-card", "style": "background: var(--card-bg); border: 1px solid var(--border-color); color: var(--text-color);"},
                    children=[
                        ElementNode("h3", attributes={"style": "margin: 0 0 10px 0; font-size: 18px;"}, children=[TextNode("Recent records")]),
                        ElementNode(
                            "table",
                            attributes={"style": "width: 100%; border-collapse: collapse; font-size: 14px;"},
                            children=[
                                ElementNode("thead", children=[ElementNode("tr", children=[ElementNode("th", attributes={"style": "text-align: left; padding: 10px 12px; color: var(--muted-color); border-bottom: 1px solid rgba(148, 163, 184, 0.2);"}, children=[TextNode("Customer")]), ElementNode("th", attributes={"style": "text-align: left; padding: 10px 12px; color: var(--muted-color); border-bottom: 1px solid rgba(148, 163, 184, 0.2);"}, children=[TextNode("Status")]), ElementNode("th", attributes={"style": "text-align: left; padding: 10px 12px; color: var(--muted-color); border-bottom: 1px solid rgba(148, 163, 184, 0.2);"}, children=[TextNode("Amount")])])]),
                                ElementNode("tbody", children=[
                                    ElementNode("tr", children=[ElementNode("td", attributes={"style": "padding: 10px 12px; border-bottom: 1px solid rgba(148, 163, 184, 0.2); color: var(--text-color);"}, children=[TextNode("Ava Chen")]), ElementNode("td", attributes={"style": "padding: 10px 12px; border-bottom: 1px solid rgba(148, 163, 184, 0.2); color: var(--muted-color);"}, children=[TextNode("Signed")]), ElementNode("td", attributes={"style": "padding: 10px 12px; border-bottom: 1px solid rgba(148, 163, 184, 0.2); color: var(--text-color); font-weight: 600;"}, children=[TextNode("$3,200")])]),
                                    ElementNode("tr", children=[ElementNode("td", attributes={"style": "padding: 10px 12px; border-bottom: 1px solid rgba(148, 163, 184, 0.2); color: var(--text-color);"}, children=[TextNode("Liam Ortiz")]), ElementNode("td", attributes={"style": "padding: 10px 12px; border-bottom: 1px solid rgba(148, 163, 184, 0.2); color: var(--muted-color);"}, children=[TextNode("Pending")]), ElementNode("td", attributes={"style": "padding: 10px 12px; border-bottom: 1px solid rgba(148, 163, 184, 0.2); color: var(--text-color); font-weight: 600;"}, children=[TextNode("$1,080")])]),
                                    ElementNode("tr", children=[ElementNode("td", attributes={"style": "padding: 10px 12px; color: var(--text-color);"}, children=[TextNode("Sofia Patel")]), ElementNode("td", attributes={"style": "padding: 10px 12px; color: var(--muted-color);"}, children=[TextNode("Reviewed")]), ElementNode("td", attributes={"style": "padding: 10px 12px; color: var(--text-color); font-weight: 600;"}, children=[TextNode("$4,950")])]),
                                ]),
                            ],
                        ),
                    ],
                ),
            ],
        )
        return build_layout("Dashboard", content)


class AboutPage(Component):
    def render(self):
        content = ElementNode(
            "div",
            attributes={"class": "app-card", "style": "background: var(--card-bg); border: 1px solid var(--border-color); color: var(--text-color);"},
            children=[
                ElementNode("h2", attributes={"style": "margin: 0 0 10px 0; font-size: 24px;"}, children=[TextNode("About")]),
                ElementNode("p", attributes={"style": "margin: 0 0 16px 0; color: var(--muted-color); line-height: 1.7;"}, children=[TextNode("This Django starter demonstrates how Tvesa can power a clean app-style UI with reusable layouts and rich content.")]),
                ElementNode("div", attributes={"style": "padding: 12px 14px; border-radius: 12px; background: rgba(79, 70, 229, 0.12);"}, children=[ElementNode("strong", children=[TextNode("Built for experimentation")]), ElementNode("p", attributes={"style": "margin: 8px 0 0 0; color: var(--muted-color);"}, children=[TextNode("Use these views as a foundation for your own product UI.")])]),
            ],
        )
        return build_layout("About", content)


def render_page(component_class):
    page = component_class()
    node = page.render()
    html = render(node)
    return HttpResponse(html, content_type="text/html; charset=utf-8")


def home(request):
    return render_page(HomePage)


def dashboard(request):
    return render_page(DashboardPage)


def about(request):
    return render_page(AboutPage)
