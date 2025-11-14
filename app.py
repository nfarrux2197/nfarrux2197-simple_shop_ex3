from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///product.db'

db = SQLAlchemy(app)

class Product(db.Model):
    tablename = 'products'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=True)
    price = db.Column(db.Float, nullable=True)
    memory = db.Column(db.Integer, nullable=True)
    protsessor = db.Column(db.String(150), nullable=True)
    camera = db.Column(db.String(150))
    displey = db.Column(db.String(150))
    image = db.Column(db.Text, nullable=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/add_product')
def add_product():
    return render_template('add_product.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/product_detail/<int:id>')
def product_detail():
    product = Product.query.get_or_404(id)
    popular_products = Product.query.all()
    return render_template('product_detail.html', product=product, popular_products=popular_products)

@app.route('/products')
def products():
    products = Product.query.all()
    return render_template('products.html', products=products)









if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run(debug=True)