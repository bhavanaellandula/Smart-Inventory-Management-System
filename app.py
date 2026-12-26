from flask import Flask, render_template, request, redirect, url_for
from database import (
    get_all_products,
    add_product,
    get_product_by_id,
    update_product,
    delete_product
)
from database import (
    get_all_products,
    add_product,
    get_product_by_id,
    update_product,
    delete_product,
    search_products
)
from database import (
    get_all_products,
    add_product,
    get_product_by_id,
    update_product,
    delete_product,
    search_products,
    get_low_stock_products
)
from database import (
    get_all_products,
    add_product,
    get_product_by_id,
    update_product,
    delete_product,
    search_products,
    get_low_stock_products,
    add_stock
)
from database import (
    get_all_products,
    add_product,
    get_product_by_id,
    update_product,
    delete_product,
    search_products,
    get_low_stock_products,
    add_stock,
    remove_stock
)
from database import (
    get_all_products,
    add_product,
    get_product_by_id,
    update_product,
    delete_product,
    search_products,
    get_low_stock_products,
    add_stock,
    remove_stock,
    record_sale
)
from database import (
    get_all_products, add_product, get_product_by_id,
    update_product, delete_product, search_products,
    get_low_stock_products, add_stock, remove_stock,
    record_sale, get_all_sales
)
from database import (
    get_all_products, add_product, get_product_by_id,
    update_product, delete_product, search_products,
    get_low_stock_products, add_stock, remove_stock,
    record_sale, get_all_sales, get_sales_summary
)
from database import (
    get_all_products, add_product, get_product_by_id,
    update_product, delete_product, search_products,
    get_low_stock_products, add_stock, remove_stock,
    record_sale, get_all_sales, get_sales_summary,
    get_dashboard_stats
)
app = Flask(__name__)


@app.route('/')
def home():
    stats = get_dashboard_stats()
    return render_template('index.html', stats=stats)


@app.route('/products')
def products():
    all_products = get_all_products()
    return render_template('products.html', products=all_products)

@app.route('/search')
def search():
    search_term = request.args.get('query', '').strip()

    results = search_products(search_term)

    return render_template(
        'products.html',
        products=results,
        search_term=search_term
    )


@app.route('/add_product', methods=['POST'])
def add_new_product():
    name = request.form['name']
    category = request.form['category']
    price = float(request.form['price'])
    quantity = int(request.form['quantity'])
    min_stock = int(request.form['min_stock'])

    add_product(name, category, price, quantity, min_stock)

    return redirect(url_for('products'))


@app.route('/edit_product/<int:product_id>', methods=['GET', 'POST'])
def edit_product(product_id):

    product = get_product_by_id(product_id)

    if product is None:
        return "Product not found", 404

    if request.method == 'POST':
        name = request.form['name']
        category = request.form['category']
        price = float(request.form['price'])
        quantity = int(request.form['quantity'])
        min_stock = int(request.form['min_stock'])

        update_product(
            product_id, name, category, price, quantity, min_stock
        )

        return redirect(url_for('products'))

    return render_template('edit_product.html', product=product)

@app.route('/delete_product/<int:product_id>', methods=['POST'])
def delete_existing_product(product_id):
    delete_product(product_id)
    return redirect(url_for('products'))

@app.route('/low_stock')
def low_stock():
    products = get_low_stock_products()

    return render_template(
        'low_stock.html',
        products=products
    )

@app.route('/add_stock', methods=['POST'])
def add_stock_route():

    product_id = int(request.form['product_id'])
    quantity = int(request.form['quantity'])

    if quantity > 0:
        add_stock(product_id, quantity)

    return redirect(url_for('products'))

@app.route('/remove_stock', methods=['POST'])
def remove_stock_route():

    product_id = int(request.form['product_id'])
    quantity = int(request.form['quantity'])

    if quantity > 0:
        remove_stock(product_id, quantity)

    return redirect(url_for('products'))

@app.route('/sales', methods=['GET', 'POST'])
def sales():

    if request.method == 'POST':

        product_id = int(request.form['product_id'])
        quantity = int(request.form['quantity'])

        success = record_sale(product_id, quantity)

        if success:
            return redirect(url_for('sales'))

        return "Sale failed! Check product availability and quantity.", 400

    products = get_all_products()
    sales_history = get_all_sales()

    return render_template(
    'sales.html',
    products=products,
    sales_history=sales_history
)

@app.route('/reports')
def reports():
    summary = get_sales_summary()

    return render_template(
        'reports.html',
        summary=summary
    )

if __name__ == '__main__':
    app.run(debug=True)