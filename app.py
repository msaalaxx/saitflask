from flask import Flask, render_template, request, url_for
from werkzeug.utils import redirect

app = Flask(__name__)

posts = [
    {
        'id': 1,
        'title': 'Первая статья',
        'content': 'Ммой первый сайт'
    },
    {
        'id': 2,
        'title': 'Вторая статья',
        'content': 'My first sait'
    },
    {
        'id': 3,
        'title': 'Третья статья',
        'content': 'Salam aleykum'
    }
]

next_id = 4

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/posts')
def posts_list():
    return render_template('posts.html', posts=posts)

@app.route('/post/<int:post_id>')
def post_detail(post_id):
    post = next((p for p in posts if p['id'] == post_id), None)
    if post is None:
        return 'Статья не найдена', 404
    return render_template('post.html', post=post)

@app.route('/add_post', methods=['GET', 'POST'])
def add_post():
    global next_id
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        if title and content:
            new_post = {
                'id': next_id,
                'title': title,
                'content': content
            }
            posts.append(new_post)
            next_id += 1
            return redirect(url_for('posts_list'))
    return render_template('add_post.html')


if __name__ == '__main__':
    app.run(debug=True)