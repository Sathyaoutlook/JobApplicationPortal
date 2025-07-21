from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your_blog_secret_key'

# In-memory database for blog posts
# In a real application, this would be a database
posts = [
    {
        "id": 1,
        "title": "Getting Started with Flask",
        "author": "Admin",
        "date": datetime(2023, 7, 10),
        "content": """
        <p>Flask is a lightweight WSGI web application framework. It is designed to make getting started quick and easy, with the ability to scale up to complex applications. It began as a simple wrapper around Werkzeug and Jinja and has become one of the most popular Python web application frameworks.</p>
        <p>To start a new Flask project, you typically need to:</p>
        <ol>
            <li>Create a virtual environment: <code>python -m venv venv</code></li>
            <li>Activate it: <code>source venv/bin/activate</code> (Linux/macOS) or <code>venv\\Scripts\\activate</code> (Windows)</li>
            <li>Install Flask: <code>pip install Flask</code></li>
            <li>Create an <code>app.py</code> file and write your first Flask application.</li>
        </ol>
        <p>Here's a basic "Hello, World!" Flask app:</p>
        <pre><code class="python">from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello, World!'

if __name__ == '__main__':
    app.run(debug=True)</code></pre>
        <p>Run <code>python app.py</code> and navigate to <code>http://127.0.0.1:5000/</code> in your browser!</p>
        """,
        "tags": ["Flask", "Python", "Web Development"]
    },
    {
        "id": 2,
        "title": "The Joys of Learning New Things",
        "author": "Admin",
        "date": datetime(2023, 7, 15),
        "content": """
        <p>There's a unique satisfaction that comes from delving into a new subject or mastering a new skill. The initial struggle, the small victories, and finally, the "aha!" moment when everything clicks into place – it's an incredibly rewarding journey.</p>
        <p>Whether it's a new programming language, a musical instrument, or a foreign language, the process of learning expands our minds and opens up new perspectives. It keeps life interesting and prevents stagnation.</p>
        <p>What new things are you learning these days?</p>
        """,
        "tags": ["Learning", "Personal Growth", "Motivation"]
    },
    {
        "id": 3,
        "title": "A Recipe for Perfect Homemade Pizza",
        "author": "Guest Chef",
        "date": datetime(2023, 7, 18),
        "content": """
        <p>Nothing beats the taste of a fresh, homemade pizza. Here's a simple recipe to get you started:</p>
        <h3>Ingredients:</h3>
        <ul>
            <li>For the Dough:
                <ul>
                    <li>1 cup warm water (105-115°F)</li>
                    <li>1 tsp active dry yeast</li>
                    <li>1 tsp sugar</li>
                    <li>2.5 cups all-purpose flour</li>
                    <li>2 tbsp olive oil</li>
                    <li>1 tsp salt</li>
                </ul>
            </li>
            <li>For the Toppings:
                <ul>
                    <li>1/2 cup pizza sauce</li>
                    <li>1 cup shredded mozzarella cheese</li>
                    <li>Your favorite toppings (pepperoni, mushrooms, peppers, onions, etc.)</li>
                </ul>
            </li>
        </ul>
        <h3>Instructions:</h3>
        <ol>
            <li>In a large bowl, combine warm water, sugar, and yeast. Let sit for 5-10 minutes until foamy.</li>
            <li>Stir in flour, olive oil, and salt. Mix until a shaggy dough forms. Knead on a lightly floured surface for 5-7 minutes until smooth and elastic.</li>
            <li>Place dough in a greased bowl, cover, and let rise in a warm place for 1-1.5 hours, or until doubled in size.</li>
            <li>Preheat oven to 475°F (245°C) with a pizza stone or baking steel if you have one.</li>
            <li>Punch down dough and roll out to desired thickness on a lightly floured surface. Transfer to a pizza peel or parchment paper.</li>
            <li>Spread sauce, sprinkle cheese, and add toppings.</li>
            <li>Bake for 10-15 minutes, or until crust is golden and cheese is bubbly.</li>
            <li>Slice and enjoy!</li>
        </ol>
        """,
        "tags": ["Recipe", "Cooking", "Food"]
    }
]

@app.route('/')
def index():
    # Sort posts by date, most recent first
    sorted_posts = sorted(posts, key=lambda p: p['date'], reverse=True)
    return render_template('index.html', posts=sorted_posts)

@app.route('/post/<int:post_id>')
def post_detail(post_id):
    post = next((p for p in posts if p['id'] == post_id), None)
    if post:
        return render_template('post_detail.html', post=post)
    flash('Blog post not found!', 'danger')
    return redirect(url_for('index'))

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True, port=5024)