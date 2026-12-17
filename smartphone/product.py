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
<link href="assets/css/module-css/shop-sidebar.css" rel="stylesheet">
<link href="assets/css/module-css/shop-page.css" rel="stylesheet">
<link href="assets/css/module-css/popular-product.css" rel="stylesheet">
<link href="assets/css/module-css/cta.css" rel="stylesheet">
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
        
        <!-- page-title -->


        <!-- shop-page-section -->
        <section class="shop-page-section pt_60 pb_120">
            <div class="large-container">
                
                <div class="shop-sidebar style-two shop-filter-content pt_40 pb_40 pl_30 pr_30">
                    <div class="filter-close-icon"><a href="javascript:void(0);"><i class="far fa-times"></i></a></div>
                    <div class="table-outer">
                        <table class="sidebar-table">
                            <tbody>
                                <tr></tr>
                                   
                                    <td>
                                        <div class="category-widget">
                                            <div class="widget-title mb_30">
                                                <h4>Product Categories</h4>
                                            </div>
                                           
                                        </div>
                                    </td>
                                </tr>
                            </tbody>    
                        </table>
                    </div>
                </div>
                
                <div class="our-shop fluid">
                    <div class="wrapper grid">
                        <div class="shop-grid-content">
                            <div class="inner-container clearfix">
                                <div class="shop-block-one">
                                    <div class="inner-box">
                                        <div class="image-box">
                                          <figure class="image"><img src="vivo2.jpg" alt=""></figure>
                                        </div>
                                        <div class="lower-content">
                                            <span class="text">Dress</span>
                                           
                                            <h4><a href="shop-details.html">Avengers Action Figure figurine Thano</a></h4>
                                           
                                            <button onclick="window.location.href='productdetails.py'" type="button" class="theme-btn btn-one">Product Details</button>
                                        </div>
                                    </div>
                                </div>
                                <div class="shop-block-one">
                                    <div class="inner-box">
                                        <div class="image-box">
                                           
                                            <figure class="image"><img src="oppo2.jpg" alt=""></figure>
                                        </div>
                                        <div class="lower-content">
                                            <span class="text">Sticker</span>
                                            
                                            <h4><a href="shop-details.html">Marvel Spider-Man  Basic Superhero Action</a></h4>
                                           
                                            <button onclick="window.location.href='productdetails.py'" type="button" class="theme-btn btn-one href="productdetails.py">Product Details</button>
                                        </div>
                                    </div>
                                </div>
                                
                                </div>
                            </div>
                        </div>
                    </div>    
                </div>
            </div>
        </section>""")
import footer
     