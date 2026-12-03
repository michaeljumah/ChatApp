# Water Solutions Business Website

A customisable Flask business website starter for water purification, water pumps and solar water heaters. It includes a responsive homepage, product catalogue, product detail pages, service/about/contact pages and WhatsApp enquiry links.

## 1. Requirements

- Python 3.10 or newer
- pip
- Internet connection for the sample Unsplash product photos and Google Fonts

## 2. Run locally

### Windows PowerShell

```powershell
cd water_business_site
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### Ubuntu / Linux

```bash
cd water_business_site
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

## 3. Customise your business details

Open `app.py` and edit the `BUSINESS` dictionary:

- `name`: your business name
- `tagline`: your headline
- `phone_display`: phone number displayed on the website
- `phone_link`: WhatsApp number in international format, digits only (Kenya example: `2547XXXXXXXX`)
- `email`: your business email
- `location`: your address or service area

You can also set `BUSINESS_NAME` and `SECRET_KEY` as environment variables.

## 4. Customise products

In `app.py`, edit the `PRODUCTS` list. Each product has:

- `id`: unique integer
- `name`: product name
- `category`: catalogue category
- `price`: displayed price or "Request a quote"
- `badge`: optional label
- `image`: image URL (or a path under `static/images/`)
- `summary`: short catalogue description
- `description`: full product description

Add or remove dictionary entries as needed. Product data is intentionally kept in one simple place for easy editing. This starter does not include an admin dashboard or database.

## 5. Change images and colours

- CSS: `static/css/style.css`
- JavaScript: `static/js/main.js`
- Local images: place files in `static/images/` and reference them as `url_for('static', filename='images/your-photo.jpg')` in templates or `/static/images/your-photo.jpg` in product data.
- Brand colours are defined near the top of `style.css` under `:root`.

Use photos you own or have permission to use. Sample images are loaded from Unsplash and require internet access.

## 6. WhatsApp

All product enquiry buttons use the WhatsApp number in `BUSINESS["phone_link"]`. Replace the sample number with your actual WhatsApp number, including country code and without `+`, spaces or dashes.

## 7. Important before going live

- Replace sample business name, phone, email, location, prices, descriptions and photos.
- Test all links and forms.
- The contact form is a front-end demo: it does not email or save enquiries. Connect an email service or backend handler before production.
- This starter has no checkout, payment processing, customer accounts or admin dashboard.
- Run with `debug=False` in production and use a production WSGI server such as Gunicorn behind Nginx.
- Add HTTPS, a strong secret key, backups and server-side validation before launch.

## 8. Production example (Ubuntu)

```bash
pip install gunicorn
gunicorn --workers 3 --bind 127.0.0.1:8000 app:app
```

Configure Nginx to proxy your domain to `127.0.0.1:8000`, then enable HTTPS with your certificate provider. Do not expose Flask's development server directly to the public internet.
