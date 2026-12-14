import os
from flask import Flask, render_template, request, abort

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "change-this-development-secret")

# CUSTOMISE THESE SETTINGS FOR YOUR BUSINESS
BUSINESS = {
    "name": os.environ.get("BUSINESS_NAME", "BASIL AquaSolutions"),
    "tagline": "Clean water. Reliable flow. Smarter energy.",
    "phone_display": "+254 742025113",
    "phone_link": "+254 742025113",  # WhatsApp number: country code + number, no + or spaces
    "email": "mosibasil1@gmail.com",
    "location": "Nairobi, Kenya",
    "whatsapp_message": "Hello, I would like to enquire about your products and services."
}

# Replace sample products, descriptions, prices and image paths with your own.
PRODUCTS = [
    {
        "id": 1, "name": "Domestic Water Purifier", "category": "Water Purification",
        "price": "KES 18,500", "badge": "Popular", "image": "https://images.unsplash.com/photo-1548839140-29a749e1cf4d?auto=format&fit=crop&w=900&q=85",
        "summary": "A practical filtration solution for cleaner, better-tasting drinking water.",
        "description": "A compact domestic water purification option for homes and small offices. Contact us to confirm the right filtration stages and capacity for your water source."
    },
    {
        "id": 2, "name": "Reverse Osmosis System", "category": "Water Purification",
        "price": "Request a quote", "badge": "Advanced", "image": "https://images.unsplash.com/photo-1564419320461-6870880221ad?auto=format&fit=crop&w=900&q=85",
        "summary": "Multi-stage water treatment for applications that need advanced purification.",
        "description": "Reverse osmosis systems can be configured for different water quality and output requirements. Ask us about a site assessment and system sizing."
    },
    {
        "id": 3, "name": "Submersible Water Pump", "category": "Water Pumps",
        "price": "KES 32,000", "badge": "", "image": "https://images.unsplash.com/photo-1581092160562-40aa08e78837?auto=format&fit=crop&w=900&q=85",
        "summary": "A dependable pumping option for boreholes, tanks and water transfer.",
        "description": "Pump selection depends on borehole depth, required flow rate, head and power supply. Share your requirements for a suitable recommendation."
    },
    {
        "id": 4, "name": "Solar Water Pumping Kit", "category": "Water Pumps",
        "price": "Request a quote", "badge": "Energy saving", "image": "https://images.unsplash.com/photo-1509391366360-2e959784a276?auto=format&fit=crop&w=900&q=85",
        "summary": "Solar-powered pumping solutions for farms, homes and remote sites.",
        "description": "A solar pumping package can be designed around your water source, pumping height, daily water demand and available solar resource."
    },
    {
        "id": 5, "name": "Solar Water Heater", "category": "Solar Water Heaters",
        "price": "KES 85,000", "badge": "Efficient", "image": "https://images.unsplash.com/photo-1508514177221-188b1cf16e9d?auto=format&fit=crop&w=900&q=85",
        "summary": "Harness solar energy to help reduce water-heating electricity costs.",
        "description": "Solar water heater sizes and configurations vary by household demand, roof conditions and installation requirements. Contact us for a quotation."
    },
    {
        "id": 6, "name": "Water Storage Tank", "category": "Water Storage",
        "price": "Request a quote", "badge": "", "image": "https://images.unsplash.com/photo-1518837695005-2083093ee35b?auto=format&fit=crop&w=900&q=85",
        "summary": "Water storage options for domestic, commercial and agricultural use.",
        "description": "Tell us your preferred capacity and installation location and we will help you identify a suitable storage solution."
    }
]

@app.context_processor
def inject_globals():
    return {"business": BUSINESS}

@app.route("/")
def home():
    return render_template("index.html", products=PRODUCTS[:3])

@app.route("/products")
def products():
    category = request.args.get("category", "").strip()
    query = request.args.get("q", "").strip().lower()
    filtered = PRODUCTS
    if category:
        filtered = [p for p in filtered if p["category"] == category]
    if query:
        filtered = [p for p in filtered if query in p["name"].lower() or query in p["summary"].lower()]
    categories = sorted({p["category"] for p in PRODUCTS})
    return render_template("products.html", products=filtered, categories=categories, selected=category, query=query)

@app.route("/products/<int:product_id>")
def product_detail(product_id):
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if not product:
        abort(404)
    return render_template("product.html", product=product)

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/services")
def services():
    return render_template("services.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    sent = False
    if request.method == "POST":
        # This demo form opens an email/WhatsApp contact path; no data is stored.
        sent = True
    return render_template("contact.html", sent=sent)

@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5001,
        # app.run(host='127.0.0.1', port=5001)
        debug=False
    )


