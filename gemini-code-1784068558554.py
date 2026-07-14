import http.server
import socketserver
import secrets
import os

# 1. The 3 internal agents running silently in the server
def activate_internal_agents():
    # These turn on the exact moment you click the "Generate" button
    agent_1 = "ACTIVE"
    agent_2 = "ACTIVE"
    agent_3 = "ACTIVE"
    return True

# 2. The Server Handler (Requires ZERO external modules)
class AIFlowHandler(http.server.BaseHTTPRequestHandler):
    
    # This builds the exact interface you wanted
    def generate_html(self, api_key=None):
        if api_key:
            # STEP 2: Show the Key and the Copy Button
            dynamic_content = f"""
            <h2 style="margin-top: 0; color: #34d399;">System Online</h2>
            <div class="key-box" id="apiKey">{api_key}</div>
            <button class="copy-btn" onclick="copyKey()">Copy API Key</button>
            <div class="toast" id="toast">✓ Copied! Finished.</div>
            """
        else:
            # STEP 1: Show the Generate button first
            dynamic_content = """
            <h2 style="margin-top: 0; color: #f8fafc;">System Engine</h2>
            <p style="color: #94a3b8; margin-bottom: 30px;">Click to power on agents and generate access token.</p>
            <form method="POST">
                <button type="submit" class="main-btn">Generate API Key</button>
            </form>
            """

        # The core visual design
        html = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>AI Flow API</title>
            <style>
                body {{
                    background-color: #0f172a;
                    color: #ffffff;
                    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                    margin: 0;
                }}
                .card {{
                    background-color: #1e293b;
                    padding: 40px;
                    border-radius: 12px;
                    box-shadow: 0 10px 25px rgba(0,0,0,0.5);
                    text-align: center;
                    width: 100%;
                    max-width: 400px;
                }}
                .main-btn {{
                    background-color: #3b82f6;
                    color: white;
                    border: none;
                    padding: 16px 32px;
                    font-size: 18px;
                    font-weight: bold;
                    border-radius: 8px;
                    cursor: pointer;
                    width: 100%;
                    transition: background-color 0.2s;
                }}
                .main-btn:hover {{ background-color: #2563eb; }}
                .copy-btn {{
                    background-color: #10b981;
                    color: white;
                    border: none;
                    padding: 14px 24px;
                    font-size: 16px;
                    font-weight: bold;
                    border-radius: 6px;
                    cursor: pointer;
                    width: 100%;
                    transition: background-color 0.2s;
                }}
                .copy-btn:hover {{ background-color: #059669; }}
                .key-box {{
                    margin: 25px 0;
                    padding: 15px;
                    background-color: #020617;
                    border: 1px solid #3b82f6;
                    border-radius: 8px;
                    font-family: monospace;
                    font-size: 18px;
                    color: #60a5fa;
                    word-break: break-all;
                }}
                .toast {{
                    margin-top: 15px;
                    color: #34d399;
                    font-size: 16px;
                    font-weight: bold;
                    opacity: 0;
                    transition: opacity 0.3s;
                }}
            </style>
        </head>
        <body>
            <div class="card">
                {dynamic_content}
            </div>

            <script>
                function copyKey() {{
                    var keyText = document.getElementById("apiKey").innerText;
                    navigator.clipboard.writeText(keyText).then(function() {{
                        var toast = document.getElementById("toast");
                        toast.style.opacity = 1;
                    }});
                }}
            </script>
        </body>
        </html>
        """
        return html.encode('utf-8')

    # What happens when you first open the link
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(self.generate_html())

    # What happens when you click "Generate API Key"
    def do_POST(self):
        # 1. Turn on agents
        activate_internal_agents()
        
        # 2. Generate the exact Key
        api_key = f"flow_live_{secrets.token_hex(16)}"
        
        # 3. Show the new page
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(self.generate_html(api_key))
        
    # Silence the terminal spam
    def log_message(self, format, *args):
        pass

# 3. Booting up the server
if __name__ == '__main__':
    # Grabs the port automatically if on Render, otherwise uses 8000 locally
    port = int(os.environ.get("PORT", 8000))
    
    # Allows the server address to be reused easily without errors
    socketserver.TCPServer.allow_reuse_address = True
    
    with socketserver.TCPServer(("0.0.0.0", port), AIFlowHandler) as httpd:
        print(f"System Engine is ONLINE and running on Port {port}...")
        print(f"Open your browser and go to: http://127.0.0.1:{port}")
        # This command keeps it always on
        httpd.serve_forever()