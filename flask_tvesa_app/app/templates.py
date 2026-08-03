from tvesa import ElementNode, TextNode


def layout(title, content):
    return ElementNode(
        "div",
        attributes={
            "id": "app-shell",
            "style": "min-height: 100vh; background: linear-gradient(135deg, #020617 0%, #111827 100%); font-family: 'Segoe UI', Arial, sans-serif; padding: 24px; color: #f8fafc; transition: all 0.2s ease; --shell-bg: linear-gradient(135deg, #020617 0%, #111827 100%); --panel-bg: #0f172a; --text-color: #f8fafc; --muted-color: #cbd5e1; --border-color: rgba(148, 163, 184, 0.2); --card-bg: #111827; --pill-bg: rgba(255, 255, 255, 0.12); --pill-text: #ffffff; --input-bg: #111827; --link-color: #e2e8f0;"
        },
        children=[
            ElementNode(
                "style",
                children=[TextNode(" :root{color-scheme:dark;} body{margin:0;background:#020617;} .app-card{border:1px solid var(--border-color);border-radius:18px;padding:16px;background:var(--card-bg);box-shadow:0 12px 30px rgba(15,23,42,0.12);} .app-pill{display:inline-flex;align-items:center;gap:8px;border-radius:999px;padding:8px 12px;font-size:13px;font-weight:600;background:var(--pill-bg);color:var(--pill-text);} .app-input{width:100%;padding:10px 12px;border-radius:10px;border:1px solid var(--border-color);background:var(--input-bg);color:var(--text-color);outline:none;} ")],
            ),
            ElementNode(
                "div",
                attributes={"id": "app-panel", "style": "max-width: 1280px; margin: 0 auto; background: var(--panel-bg); border-radius: 24px; box-shadow: 0 20px 45px rgba(2, 6, 23, 0.45); overflow: hidden; border: 1px solid var(--border-color);"},
                children=[
                    ElementNode(
                        "div",
                        attributes={"id": "app-header", "style": "background: linear-gradient(90deg, #4f46e5 0%, #7c3aed 100%); color: white; padding: 28px 32px;"},
                        children=[
                            ElementNode(
                                "div",
                                attributes={"style": "display: flex; justify-content: space-between; align-items: center; gap: 16px; flex-wrap: wrap;"},
                                children=[
                                    ElementNode("div", children=[
                                        ElementNode("h1", attributes={"style": "margin: 0 0 8px 0; font-size: 28px;"}, children=[TextNode(title)]),
                                        ElementNode("p", attributes={"style": "margin: 0; opacity: 0.9;"}, children=[TextNode("A polished starter experience built with Flask and Tvesa")]),
                                    ]),
                                    ElementNode(
                                        "label",
                                        attributes={"id": "theme-label", "style": "display: inline-flex; align-items: center; gap: 8px; padding: 8px 12px; border-radius: 999px; background: rgba(255,255,255,0.14); cursor: pointer; font-size: 14px; color: #fff;"},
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
                                attributes={"id": "app-sidebar", "style": "width: 250px; background: var(--panel-bg); color: var(--text-color); padding: 22px 18px; display: flex; flex-direction: column; gap: 10px;"},
                                children=[
                                    ElementNode("div", attributes={"style": "font-size: 12px; text-transform: uppercase; letter-spacing: 0.12em; opacity: 0.7; margin-bottom: 10px;"}, children=[TextNode("Workspace")]),
                                    ElementNode("a", attributes={"href": "/", "style": "text-decoration: none; color: var(--text-color); font-weight: 600; padding: 10px 12px; border-radius: 10px; background: rgba(255,255,255,0.12);"}, children=[TextNode("Overview")]),
                                    ElementNode("a", attributes={"href": "/dashboard", "style": "text-decoration: none; color: var(--text-color); padding: 10px 12px; border-radius: 10px; opacity: 0.9;"}, children=[TextNode("Dashboard")]),
                                    ElementNode("a", attributes={"href": "/about", "style": "text-decoration: none; color: var(--text-color); padding: 10px 12px; border-radius: 10px; opacity: 0.9;"}, children=[TextNode("About")]),
                                ],
                            ),
                            ElementNode("div", attributes={"style": "flex: 1; display: flex; flex-direction: column;"}, children=[
                                ElementNode(
                                    "nav",
                                    attributes={"id": "app-nav", "style": "padding: 18px 32px; border-bottom: 1px solid var(--border-color); display: flex; gap: 14px; flex-wrap: wrap; background: var(--panel-bg);"},
                                    children=[
                                        ElementNode("a", attributes={"href": "/", "style": "text-decoration: none; color: var(--text-color); font-weight: 600; padding: 8px 12px; border-radius: 999px; background: rgba(79, 70, 229, 0.22);"}, children=[TextNode("Home")]),
                                        ElementNode("a", attributes={"href": "/dashboard", "style": "text-decoration: none; color: var(--text-color); font-weight: 600; padding: 8px 12px; border-radius: 999px; background: rgba(255,255,255,0.06);"}, children=[TextNode("Dashboard")]),
                                        ElementNode("a", attributes={"href": "/about", "style": "text-decoration: none; color: var(--text-color); font-weight: 600; padding: 8px 12px; border-radius: 999px; background: rgba(255,255,255,0.06);"}, children=[TextNode("About")]),
                                    ],
                                ),
                                ElementNode("div", attributes={"id": "app-content", "style": "padding: 32px; flex: 1; background: var(--panel-bg); color: var(--text-color);"}, children=[content]),
                            ]),
                        ],
                    ),
                ],
            ),
            ElementNode("script", children=[TextNode("(function(){var shell=document.getElementById('app-shell');var toggle=document.getElementById('theme-toggle');var themeText=document.getElementById('theme-text');var themeLabel=document.getElementById('theme-label');var panel=document.getElementById('app-panel');var sidebar=document.getElementById('app-sidebar');var nav=document.getElementById('app-nav');var content=document.getElementById('app-content');function applyTheme(isDark){var dark={shellBg:'linear-gradient(135deg, #020617 0%, #111827 100%)', panelBg:'#0f172a', text:'#f8fafc', muted:'#cbd5e1', border:'rgba(148, 163, 184, 0.2)', cardBg:'#111827', pillBg:'rgba(255,255,255,0.12)', pillText:'#ffffff', inputBg:'#111827', link:'#e2e8f0'};var light={shellBg:'linear-gradient(135deg, #f8fafc 0%, #eef2ff 100%)', panelBg:'#ffffff', text:'#0f172a', muted:'#475569', border:'#e2e8f0', cardBg:'#ffffff', pillBg:'#eef2ff', pillText:'#312e81', inputBg:'#ffffff', link:'#312e81'};var theme=isDark?dark:light;shell.style.setProperty('--shell-bg', theme.shellBg);shell.style.setProperty('--panel-bg', theme.panelBg);shell.style.setProperty('--text-color', theme.text);shell.style.setProperty('--muted-color', theme.muted);shell.style.setProperty('--border-color', theme.border);shell.style.setProperty('--card-bg', theme.cardBg);shell.style.setProperty('--pill-bg', theme.pillBg);shell.style.setProperty('--pill-text', theme.pillText);shell.style.setProperty('--input-bg', theme.inputBg);shell.style.setProperty('--link-color', theme.link);shell.style.background='var(--shell-bg)';panel.style.background='var(--panel-bg)';panel.style.borderColor='var(--border-color)';sidebar.style.background='var(--panel-bg)';sidebar.style.color='var(--text-color)';nav.style.background='var(--panel-bg)';nav.style.borderColor='var(--border-color)';content.style.background='var(--panel-bg)';content.style.color='var(--text-color)';themeText.textContent=isDark?'Dark mode':'Light mode';themeLabel.style.background=isDark?'rgba(255,255,255,0.14)':'rgba(79,70,229,0.10)';themeLabel.style.color=isDark?'#ffffff':theme.text;var cards=document.querySelectorAll('.app-card');for(var i=0;i<cards.length;i++){cards[i].style.background='var(--card-bg)';cards[i].style.borderColor='var(--border-color)';cards[i].style.color='var(--text-color)';}var pills=document.querySelectorAll('.app-pill');for(var j=0;j<pills.length;j++){pills[j].style.background='var(--pill-bg)';pills[j].style.color='var(--pill-text)';}var inputs=document.querySelectorAll('.app-input');for(var k=0;k<inputs.length;k++){inputs[k].style.background='var(--input-bg)';inputs[k].style.color='var(--text-color)';inputs[k].style.borderColor='var(--border-color)';}var anchors=document.querySelectorAll('a');for(var l=0;l<anchors.length;l++){anchors[l].style.color='var(--text-color)';}};var stored=localStorage.getItem('tvesa-theme');var initial=stored?stored==='light'?false:true:true;toggle.checked=initial;applyTheme(initial);toggle.addEventListener('change',function(){var isDark=toggle.checked;localStorage.setItem('tvesa-theme', isDark?'dark':'light');applyTheme(isDark);});})();")],
            ),
        ],
    )
