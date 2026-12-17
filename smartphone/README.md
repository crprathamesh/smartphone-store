# 📱 Smartphone Store

A smartphone e-commerce website front-end built with **Python (CGI)** and **HTML/CSS/JavaScript (Bootstrap)**. It includes pages for browsing smartphones, categories, product details, cart, checkout, login, registration and user profile.

> Phones covered: iPhone, Samsung, Oppo, Vivo, POCO and more.

## ✨ Features

- Home page with banners and featured smartphones
- Product listing and category-wise browsing
- Product details page with images and reviews
- Shopping cart and checkout pages
- User login and registration pages
- My Profile page
- About Us and Contact pages
- Responsive layout (Bootstrap based)
- Reusable header and footer shared across all pages

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| Frontend | HTML5, CSS3, JavaScript, Bootstrap, jQuery |
| Backend | Python 3.12 (CGI scripts) |
| Server | XAMPP (Apache) |

## 📁 Project Structure

```
smartphone/
├── assets/              # CSS, JS, fonts, template images
├── header.py            # Common header / navbar (imported by pages)
├── footer.py            # Common footer (imported by pages)
├── index.html           # Home page
├── product.py           # Product listing
├── catagary.py          # Categories
├── productdetails.py    # Product detail page
├── cart.py              # Cart
├── checkout.py          # Checkout
├── login.py             # Login
├── ragistration.py      # Registration
├── my profile.py        # User profile
├── about.py             # About us
├── contact.py           # Contact
└── *.jpg / *.png        # Product and banner images
```

## 🚀 How to Run (Windows + XAMPP)

1. Install **Python 3.12** at `C:/Python312/` and **XAMPP**.
2. Copy the `smartphone` folder to `C:/xampp/htdocs/`.
3. Enable CGI for Python in Apache config (`httpd.conf`):
   ```apache
   AddHandler cgi-script .py
   Options +ExecCGI
   ```
4. Start **Apache** from the XAMPP Control Panel.
5. Open in browser: `http://localhost/smartphone/index.html`

> The scripts use the shebang line `#!C:/Python312/python.exe`. If your Python is installed elsewhere, update it at the top of each `.py` file.

## 📸 Screenshots

_Add screenshots of the home page, product page and cart here._

## 🔮 Future Improvements

- Connect a database (MySQL) for products, users and orders
- Working login/registration with session handling
- Real cart and order management
- Payment gateway integration
- Admin panel to manage products

## 🙏 Credits

- UI template: **Kiddex** HTML5 template (customized for this project)

## 👤 Author

**Prathamesh Surve**
MCA Student | Full Stack Developer
📍 Pune, Maharashtra