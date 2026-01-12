from flask import Flask, render_template, redirect, request, url_for, session
import requests

app = Flask(__name__)
# Tambahkan secret_key karena kita akan menggunakan session
app.secret_key = "travelbus_rahasia" 

API_BUS = "https://jsonplaceholder.typicode.com/posts"

# Gunakan LIST GLOBAL (seperti kode awalmu) atau SESSION. 
# Di sini saya gunakan cart_data agar sesuai dengan route /cart kamu.
cart_data = []

@app.route("/")
def buses():
    response = requests.get(API_BUS)
    buses = response.json()
    return render_template("buses.html", buses=buses)

# TAMBAHKAN INI AGAR URL /home TIDAK 404
@app.route("/home")
def home():
    return render_template("home.html") # Flask mencari file dengan nama ini


@app.route("/bus/<int:bus_id>")
def bus_detail(bus_id):
    response = requests.get(f"{API_BUS}/{bus_id}")
    bus = response.json()
    return render_template("bus_detail.html", bus=bus)

@app.route("/cart")
def cart():
    # Menghitung total harga dari semua item di cart_data
    total_price = sum(item["price"] for item in cart_data)
    return render_template("cart.html", carts=cart_data, total_price=total_price)

# GABUNGKAN JADI SATU DI SINI
@app.route("/cart/add/<int:bus_id>", methods=['POST'])
def add_to_cart(bus_id):
    # 1. Ambil data dari API agar dapat Title-nya
    response = requests.get(f"{API_BUS}/{bus_id}")
    bus = response.json()

    # 2. Ambil jumlah tiket dari form (input quantity)
    quantity = int(request.form.get('quantity', 1))

    # 3. Masukkan ke cart_data sebanyak quantity yang dipilih
    for _ in range(quantity):
        cart_data.append({
            "id": bus["id"],
            "title": bus["title"],
            "price": 150000 
        })

    return redirect(url_for('cart'))

@app.route("/cart/remove/<int:index>")
def remove_cart(index):
    global cart_data
    # Cek apakah index ada di dalam list
    if 0 <= index < len(cart_data):
        cart_data.pop(index) # Menghapus hanya satu item berdasarkan posisinya
    return redirect(url_for('cart'))

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/product")
def product():
    response = requests.get(API_BUS)
    buses = response.json()
    return render_template("product.html", buses=buses)

if __name__ == "__main__":
    app.run(debug=True)