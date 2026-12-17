#!C:/Python312/python.exe
import cgi 
import cgitb 
cgitb.enable() 
#print("Content-Type:text/html\n")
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
<link href="assets/css/odometer.css" rel="stylesheet">
<link href="assets/css/jquery-ui.css" rel="stylesheet">
<link href="assets/css/color.css" id="jssDefault" rel="stylesheet">
<link href="assets/css/rtl.css" rel="stylesheet">
<link href="assets/css/style.css" rel="stylesheet">
<link href="assets/css/module-css/header.css" rel="stylesheet">
<link href="assets/css/module-css/page-title.css" rel="stylesheet">
<link href="assets/css/module-css/about.css" rel="stylesheet">
<link href="assets/css/module-css/brands.css" rel="stylesheet">
<link href="assets/css/module-css/testimonial.css" rel="stylesheet">
<link href="assets/css/module-css/highlights.css" rel="stylesheet">
<link href="assets/css/module-css/news.css" rel="stylesheet">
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
        <div class="category-menu">
            <div class="menu-backdrop"></div>
            <div class="outer-box">
                <div class="side-content">
                    <div class="close-btn"><i class="far fa-times"></i></div>
                    <ul class="option-list">
                        <li><button type="button"><i class="far fa-heart"></i></button></li>
                        <li class="shop-cart cart-toggler"><button type="button"><i class="far fa-shopping-bag"></i></button></li>
                        <li><a href="login.html"><i class="far fa-user"></i></a></li>
                    </ul>
                    <ul class="social-links">
                        <li><a href="index-3.html"><i class="icon-14"></i></a></li>
                        <li><a href="index-3.html"><i class="icon-15"></i></a></li>
                        <li><a href="index-3.html"><i class="icon-16"></i></a></li>
                        <li><a href="index-3.html"><i class="icon-17"></i></a></li>
                    </ul>
                </div>
            </div>
        </div>
        <!-- category menu end -->


        <!-- page-title -->
        <section class="page-title pt_40 pb_30">
            <div class="large-container">
              
            </div>
        </section>
        <!-- page-title -->


        <!-- about-section -->
       <section class="about-section pb_120">
            <div class="large-container">
                <div class="row align-items-center">
                    <div class="col-lg-6 col-md-12 col-sm-12 image-column">
                        <div>
                            <figure class="image image-1"><img src="mob2.jpg" alt=""></figure>
                            <figure class="image image-2"><img src="" alt=""></figure>
                            
                        </div>
                    </div>
                    <div class="col-lg-6 col-md-12 col-sm-12 content-column">
                        <div class="content-box">
                            <div class="text-box mb_35">
                                <h2>SMART PHONE</h2>
                                <p class="mb_20"><span>SERVICE</span>, with a rich legacy spanning 12 years, stands as a venerable online destination for auto the motive enthusiasts seeking a diverse range of high-quality vehicle components.</p>
                                <p>SS Retail is one of India’s fastest-growing multi-brand retail chain for mobile phones, accessories and other electronic items, with operations in 4 states i.e., Maharashtra, Karnataka, Madhya Pradesh and Goa. We deal in multiple product categories across different types of cities such as metro, mini-metro, Tier I, Tier II and Tier III and beyond cities.</p>
                            </div>
                            
                        </div>
                    </div>
                </div>
            </div>
        </section>
        <!-- about-section end -->


        <div class="slide-text style-two home-3 p_relative">

            <div class="text-inner">
                <ul class="text-list">
                    <li>APPLE</li>
                    <li>VIVO</li>
                    <li>OPPO</li>
                    <li>SAMSUNG</li>
                    <li>ONEPLUS</li>
                    <li>REALME</li>
                    <li>REDMI</li>
                    <li>INDEX</li>
                    <li>INTEL</li>
                    <li>GOOGLE</li>
                    <li>POCO</li>
                    <li>APPLE</li>
                    <li>VIVO</li>
                    <li>OPPO</li>
                    <li>SAMSUNG</li>
                    <li>ONEPLUS</li>
                    <li>REALME</li>
                    <li>REDMI</li>
                    <li>INDEX</li>
                    <li>INTEL</li>
                    <li>GOOGLE</li>
                    <li>POCO</li>
                    <li>APPLE</li>
                    <li>VIVO</li>
                    <li>OPPO</li>
                    <li>SAMSUNG</li>
                    <li>ONEPLUS</li>
                    <li>REALME</li>
                    <li>REDMI</li>
                    <li>INDEX</li>
                    <li>INTEL</li>
                    <li>GOOGLE</li>
                    <li>POCO</li>
                    
                </ul>
            </div>
        </div>


        <!-- brands-style-two -->
        
        <!-- brands-style-two end -->


        <!-- testimonial-section -->
        <section class="testimonial-section about-page mt_50">
            <div class="pattern-layer" style="background-image: url(assets/images/shape/shape-31.png);"></div>
            <div class="outer-container pt_100 p_relative">
                <span class="big-text">Testimonials</span>
                <div class="testimonial-carousel owl-carousel owl-theme owl-dots-none owl-nav-none">
                    <div class="testimonial-block-one">
                        <div class="inner-box">
                            <h4>Kenneth R. Myers</h4>
                            <span class="date">June 3, 2024</span>
                            <ul class="rating"> 
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><span>(5)</span></li>
                            </ul>
                            <p>I absolutely love this baby shop! The staff is incredibly helpful, and the selection is fantastic. I found everything I needed for my newborn, from adorable outfits to essential gear.</p>
                            <div class="author-box">
                                <figure class="thumb-box"><img src="assets/images/resource/testimonial-1.png" alt=""></figure>
                                <div class="inner">
                                    <h4><a href="shop-details.html">Creation Rotating and Musical Doll with 3D</a></h4>
                                    <h5>$83.99</h5>
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="testimonial-block-one">
                        <div class="inner-box">
                            <h4>James W. Myers</h4>
                            <span class="date">June 12, 2024</span>
                            <ul class="rating"> 
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><span>(4)</span></li>
                            </ul>
                            <p>Shopping here has been a delightful experience. The quality of the products is top-notch, and the prices are reasonable. We especially appreciate the wide range of eco-friendly</p>
                            <div class="author-box">
                                <figure class="thumb-box"><img src="assets/images/resource/testimonial-2.png" alt=""></figure>
                                <div class="inner">
                                    <h4><a href="shop-details.html">Creation Rotating and Musical Doll with 3D</a></h4>
                                    <h5>$32.99</h5>
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="testimonial-block-one">
                        <div class="inner-box">
                            <h4>James W. Myers</h4>
                            <span class="date">June 31, 2024</span>
                            <ul class="rating"> 
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><span>(4.7)</span></li>
                            </ul>
                            <p>This baby shop has been a lifesaver! As a first-time mom, I was overwhelmed, but the knowledgeable staff guided me through every purchase. The customer service is exceptional.</p>
                            <div class="author-box">
                                <figure class="thumb-box"><img src="assets/images/resource/testimonial-3.png" alt=""></figure>
                                <div class="inner">
                                    <h4><a href="shop-details.html">Creation Rotating and Musical Doll with 3D</a></h4>
                                    <h5>$83.99</h5>
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="testimonial-block-one">
                        <div class="inner-box">
                            <h4>Kenneth R. Myers</h4>
                            <span class="date">June 23, 2024</span>
                            <ul class="rating"> 
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><span>(5)</span></li>
                            </ul>
                            <p>I absolutely love this baby shop! The staff is incredibly helpful, and the selection is fantastic. I found everything I needed for my newborn, from adorable outfits to essential gear.</p>
                            <div class="author-box">
                                <figure class="thumb-box"><img src="assets/images/resource/testimonial-4.png" alt=""></figure>
                                <div class="inner">
                                    <h4><a href="shop-details.html">Creation Rotating and Musical Doll with 3D</a></h4>
                                    <h5>$16.99</h5>
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="testimonial-block-one">
                        <div class="inner-box">
                            <h4>Kenneth R. Myers</h4>
                            <span class="date">June 16, 2024</span>
                            <ul class="rating"> 
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><i class="icon-10"></i></li>
                                <li><span>(4.9)</span></li>
                            </ul>
                            <p>I absolutely love this baby shop! The staff is incredibly helpful, and the selection is fantastic. I found everything I needed for my newborn, from adorable outfits to essential gear.</p>
                            <div class="author-box">
                                <figure class="thumb-box"><img src="assets/images/resource/testimonial-5.png" alt=""></figure>
                                <div class="inner">
                                    <h4><a href="shop-details.html">Creation Rotating and Musical Doll with 3D</a></h4>
                                    <h5>$83.99</h5>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
        <!-- testimonial-section end -->


        <!-- highlights-section -->
        <section class="highlights-section pt_0">
            <div class="large-container">
                <div class="inner-container">
                    <ul class="list-item clearfix">
                        <li>
                            <div class="single-item">
                                <div class="icon-box"><img src="assets/images/icons/icon-2.png" alt=""></div>
                                <h5>Same day Product Delivery</h5>
                            </div>
                        </li>
                        <li>
                            <div class="single-item">
                                <div class="icon-box"><img src="assets/images/icons/icon-3.png" alt=""></div>
                                <h5>100% Customer Satisfaction</h5>
                            </div>
                        </li>
                        <li>
                            <div class="single-item">
                                <div class="icon-box"><img src="assets/images/icons/icon-4.png" alt=""></div>
                                <h5>Help and access is our mission</h5>
                            </div>
                        </li>
                        <li>
                            <div class="single-item">
                                <div class="icon-box"><img src="assets/images/icons/icon-5.png" alt=""></div>
                                <h5>100% quality Toy Accessories</h5>
                            </div>
                        </li>
                        <li>
                            <div class="single-item">
                                <div class="icon-box"><img src="assets/images/icons/icon-6.png" alt=""></div>
                                <h5>24/7 Support for Clients</h5>
                            </div>
                        </li>
                    </ul>
                </div>
            </div>
        </section>
        <!-- highlights-section end -->


        <!-- news-section -->
        <section class="news-section pt_120 pb_90">
            <div class="shape-layer rotate-me" style="background-image: url(assets/images/shape/shape-29.png);"></div>
            <div class="large-container">
                <div class="sec-title centred mb_50">
                    <h2>Letest Mobile <span>versions</span></h2>
                </div>
                <div class="row clearfix">
                    <div class="col-lg-3 col-md-6 col-sm-12 news-block">
                        <div class="news-block-one wow fadeInUp animated" data-wow-delay="00ms" data-wow-duration="1500ms">
                            <div class="inner-box">
                                <div class="image-box">
                                    <figure class="image"><a href="blog-details.html"><img src="poco.jpg" alt=""></a></figure>
                                    <figure class="overlay-image"><a href="blog-details.html"><img src="poco.jpg" alt=""></a></figure>
                                    <ul class="post-info">
                                        <li>June 4, 2024</li>
                                        <li><a href="blog-details.html">By Jeams</a></li>
                                    </ul>
                                </div>
                                <div class="lower-content">
                                    <h3><a href="blog-details.html">Poco F5 Pro 5G Smartphone Unveiled</a></h3>
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="col-lg-3 col-md-6 col-sm-12 news-block">
                        <div class="news-block-one wow fadeInUp animated" data-wow-delay="200ms" data-wow-duration="1500ms">
                            <div class="inner-box">
                                <div class="image-box">
                                    <figure class="image"><a href="blog-details.html"><img src="apple.jpg" alt=""></a></figure>
                                    <figure class="overlay-image"><a href="blog-details.html"><img src="apple.jpg" alt=""></a></figure>
                                    <ul class="post-info">
                                        <li>June 3, 2024</li>
                                        <li><a href="blog-details.html">By Jeams</a></li>
                                    </ul>
                                </div>
                                <div class="lower-content">
                                    <h3><a href="blog-details.html">Apple iPhone 15 Pro Max Unveiled</a></h3>
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="col-lg-3 col-md-6 col-sm-12 news-block">
                        <div class="news-block-one wow fadeInUp animated" data-wow-delay="400ms" data-wow-duration="1500ms">
                            <div class="inner-box">
                                <div class="image-box">
                                    <figure class="image"><a href="blog-details.html"><img src="vivo.jpg" alt=""></a></figure>
                                    <figure class="overlay-image"><a href="blog-details.html"><img src="vivo.jpg" alt=""></a></figure>
                                    <ul class="post-info">
                                        <li>June 2, 2024</li>
                                        <li><a href="blog-details.html">By Jeams</a></li>
                                    </ul>
                                </div>
                                <div class="lower-content">
                                    <h3><a href="blog-details.html">Vivo Y100 5G Smartphone Launched</a></h3>
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="col-lg-3 col-md-6 col-sm-12 news-block">
                        <div class="news-block-one wow fadeInUp animated" data-wow-delay="600ms" data-wow-duration="1500ms">
                            <div class="inner-box">
                                <div class="image-box">
                                    <figure class="image"><a href="blog-details.html"><img src="vivo2.jpg" alt=""></a></figure>
                                    <figure class="overlay-image"><a href="blog-details.html"><img src="vivo2.jpg" alt=""></a></figure>
                                    <ul class="post-info">
                                        <li>June 1, 2024</li>
                                        <li><a href="blog-details.html">By Jeams</a></li>
                                    </ul>
                                </div>
                                <div class="lower-content">
                                    <h3><a href="blog-details.html">Samsung Galaxy S24 Ultra Unveiled</a></h3>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
     
""")
import footer
       