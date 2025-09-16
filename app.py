from flask import Flask

app = Flask(__name__)

# HTML template as a string
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>{title}</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f4f4f4;
        }}
        .container {{
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #333;
            text-align: center;
        }}
        .menu {{
            text-align: center;
            margin: 20px 0;
        }}
        .menu a {{
            margin: 0 15px;
            text-decoration: none;
            color: #007bff;
            font-weight: bold;
        }}
        .menu a:hover {{
            color: #0056b3;
        }}
        .content {{
            margin-top: 20px;
            line-height: 1.6;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>{title}</h1>
        
        <div class="menu">
            <a href="/">Home</a>
            <a href="/about">About</a>
            <a href="/contact">Contact</a>
        </div>
        
        <div class="content">
            {content}
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    content = """
    <h2>Welcome to My Simple Flask Site!</h2>
    <p>This is a basic Flask website running on 0.0.0.0</p>
    <p>Features:</p>
    <ul>
        <li>Single file Flask application</li>
        <li>Multiple routes/pages</li>
        <li>Basic styling with CSS</li>
        <li>Listening on all network interfaces</li>
    </ul>
    """
    return HTML_TEMPLATE.format(title="Home Page", content=content)

@app.route('/about')
def about():
    content = """
    <h2>About This Site</h2>
    <p>This is a simple Flask demonstration website.</p>
    <p>It shows how to create a basic web application with multiple pages using Flask.</p>
    <p>The site is listening on 0.0.0.0, which means it's accessible from any device on the network.</p>
    """
    return HTML_TEMPLATE.format(title="About Page", content=content)

@app.route('/contact')
def contact():
    content = """
    <h2>Contact Us</h2>
    <p>Email: contact@example.com</p>
    <p>Phone: (555) 123-4567</p>
    <p>Address: 123 Web Street, Internet City</p>
    """
    return HTML_TEMPLATE.format(title="Contact Page", content=content)

@app.route('/hello/<name>')
def hello(name):
    content = f"""
    <h2>Hello, {name}!</h2>
    <p>Welcome to our Flask website.</p>
    <p>You can visit other pages using the menu above.</p>
    """
    return HTML_TEMPLATE.format(title=f"Hello {name}", content=content)

if __name__ == '__main__':
    # Run on all interfaces (0.0.0.0) and port 5000
    app.run(host='0.0.0.0', port=5000, debug=True)
