#!C:/Python312/python.exe
import cgi 
import cgitb 
cgitb.enable() 
print("Content-Type:text/html\n")
import header
print("""
<head>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/7.0.1/css/all.min.css" integrity="sha512-2SwdPD6INVrV/lHTZbO2nodKhrnDdJK9/kg2XD1r9uGqPo1cUbujc+IYdlYdEErWNu69gVcYgdxlmVmzTWnetw==" crossorigin="anonymous" referrerpolicy="no-referrer" />
<meta charset="utf-8">
<meta http-equiv="X-UA-Compatible" content="IE=edge">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=0">

<title>Kiddex - HTML 5 Template Preview</title>

<!-- Fav Icon -->
<link rel="icon" href="assets/images/favicon.ico" type="image/x-icon">

<!-- Google Fonts -->
<link href="https://fonts.googleapis.com/css2?family=Nunito:ital,wght@0,200..1000;1,200..1000&amp;display=swap" rel="stylesheet">

<!-- Stylesheets -->
<link href="assets/css/font-awesome-all.css" rel="stylesheet">
<link href="assets/css/flaticon.css" rel="stylesheet">
<link href="assets/css/owl.css" rel="stylesheet">
<link href="assets/css/bootstrap.css" rel="stylesheet">
<link href="assets/css/jquery.fancybox.min.css" rel="stylesheet">
<link href="assets/css/animate.css" rel="stylesheet">
<link href="assets/css/nice-select.css" rel="stylesheet">
<link href="assets/css/elpath.css" rel="stylesheet">
<link href="assets/css/jquery-ui.css" rel="stylesheet">
<link href="assets/css/color.css" id="jssDefault" rel="stylesheet">
<link href="assets/css/rtl.css" rel="stylesheet">
<link href="assets/css/style.css" rel="stylesheet">
<link href="assets/css/module-css/header.css" rel="stylesheet">
<link href="assets/css/module-css/page-title.css" rel="stylesheet">
<link href="assets/css/module-css/cart.css" rel="stylesheet">
<link href="assets/css/module-css/cta.css" rel="stylesheet">
<link href="assets/css/module-css/popular-product.css" rel="stylesheet">
<link href="assets/css/module-css/subscribe.css" rel="stylesheet">
<link href="assets/css/module-css/footer.css" rel="stylesheet">
<link href="assets/css/responsive.css" rel="stylesheet">

</head>
        <div class="mobile-menu">
            <div class="menu-backdrop"></div>
            <div class="close-btn"><i class="fas fa-times"></i></div>
            <nav class="menu-box">
                <div class="nav-logo"><a href="index.html"><img src="assets/images/logo.png" alt="" title=""></a></div>
                <div class="menu-outer"><!--Here Menu Will Come Automatically Via Javascript / Same Menu as in Header--></div>
                <div class="contact-info">
                    <h4>Contact Info</h4>
                    <ul>
                        <li>Chicago 12, Melborne City, USA</li>
                        <li><a href="tel:+8801682648101">+88 01682648101</a></li>
                        <li><a href="mailto:info@example.com">info@example.com</a></li>
                    </ul>
                </div>
                <div class="social-links">
                    <ul class="clearfix">
                        <li><a href="index.html"><span class="fab fa-twitter"></span></a></li>
                        <li><a href="index.html"><span class="fab fa-facebook-square"></span></a></li>
                        <li><a href="index.html"><span class="fab fa-pinterest-p"></span></a></li>
                        <li><a href="index.html"><span class="fab fa-instagram"></span></a></li>
                        <li><a href="index.html"><span class="fab fa-youtube"></span></a></li>
                    </ul>
                </div>
            </nav>
        </div>
        <!-- end mobile menu -->


        <!-- category menu  -->
     
        <!-- category menu end -->


        <!-- page-title -->
        <section class="page-title pt_40 pb_30">
            <div class="large-container">
               
            </div>
        </section>
        <!-- page-title -->


        <!-- cart section -->
        <section class="cart-section pb_150">
            <div class="large-container">
                <div class="sec-title centred pb_30">
                    <h2>Your <span>Cart</span></h2>
                </div>
                <div class="row clearfix">
                    <div class="col-lg-9 col-md-12 col-sm-12 content-side">
                        
                        <div class="table-outer mb_30">
                            <table class="cart-table">
                                <thead class="cart-header">
                                    <tr>
                                        <th>product</th>
                                        <th>price</th>
                                        <th>quantity</th>
                                        <th>total</th>
                                        <th>&nbsp;</th>
                                    </tr>    
                                </thead>
                                <tbody>
                                    <tr>
                                        <td class="product-column">
                                            <div class="product-box">
                                                <figure class="image-box"><img src="oppo.jpg" alt=""></figure>
                                                <h6><a href="shop-details.html">Gamming mobile</a></h6>    
                                            </div>
                                        </td>
                                        <td>$133</td>
                                        <td class="qty">
                                            <div class="item-quantity">
                                                <input class="quantity-spinner" type="text" value="2" name="quantity">
                                            </div>
                                        </td>
                                        <td>$266</td>
                                        <td><button class="cancel-btn"><i class="far fa-times"></i></button></td>
                                    </tr>
                                    <tr>
                                        <td class="product-column">
                                            <div class="product-box">
                                                <figure class="image-box"><img src="vivo.jpg" alt=""></figure>
                                                <h6><a href="shop-details.html">Supper gamming mobile</a></h6>    
                                            </div>
                                        </td>
                                        <td>$167.98</td>
                                        <td class="qty">
                                            <div class="item-quantity">
                                                <input class="quantity-spinner" type="text" value="1" name="quantity">
                                            </div>
                                        </td>
                                        <td>$167.98</td>
                                        <td><button class="cancel-btn"><i class="far fa-times"></i></button></td>
                                    </tr>
                                    
                                   
                                </tbody>    
                            </table>
                        </div>
                    </div>
                    <div class="col-lg-3 col-md-12 col-sm-12 sidebar-side">
                        <div class="total-cart mb_30">

                            <div class="total-box">
                                <h4>Total</h4>
                                <h5>$756.98</h5>
                            </div>
                            <div class="btn-box">
                                <button class="theme-btn btn-one" onclick="window.location.href='checkout.py'" type="button">Proceed to Checkout</button>
                            </div>
                        </div>
                    </div>
                </div>
                <div class="coupon-box">
                    
                </div>
            </div>
        </section>""")
import footer
     