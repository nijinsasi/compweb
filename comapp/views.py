from django.shortcuts import render
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import *
import random
from django.contrib.auth.models import User
from django.contrib import messages
import stripe
import re
from datetime import datetime
import logging
from django.conf import settings
from django.core.mail import send_mail
from django.shortcuts import redirect
from django.http import JsonResponse
# Create your views here.
from datetime import datetime
from datetime import datetime
def index(request):
    if request.method == 'POST':
        a=request.POST['a1']
        d=oo.objects.create(name=a)
        d.save()
        return HttpResponse('ok')
    return render(request, 'ok.html')
def ok(request):
    return render(request,'ok.html')

# def filterrate(request,a,b):
#     print(a,b)
#     d = None
#     price = upload.objects.all()
#     print(price)
#     l=[]
#     for i in price:
#         print(i.price,'ooooo')
#         if i.price >a :
#             print(i.price,'jygkujh')
#             if i.price < b :
#                 d=upload.objects.filter(price=i.price)
#                 print(d,'iuhi')
#                 l.append(d)
#             else:
#                 messages.error(request, "No product available")
#                 return render(request, 'product.html')
#     print(l)
#     return render(request, 'product.html', {'t': l})
#
#     return HttpResponse('ok')
def filterrate(request, a, b):
    if 'id' in request.session:
        try:
            # Retrieve all Upload instances
            products = upload.objects.filter(price__gt=a, price__lt=b)

            if not products:
                messages.error(request, "No products available in the specified price range.")
                return render(request, 'product.html')

            # Create a list of product objects
            product_list = list(products)
            # return redirect(pr_det,product_list)
            return render(request, 'product.html', {'t': product_list})

        except Exception as e:
            # Handle exceptions appropriately
            messages.error(request, f"An error occurred: {e}")
            return render(request, 'product.html')

        # if price > a:
        #     if price < b:
        #         d=price
        #     else:
        #         messages.error(request, "no product available")
        #         return render(request, 'product.html', )
        # return render(request,'product.html',)
    else:
        return render(request,'login.html')
# def pr_det(request,product_list):
#     return render(request, 'product.html', {'t': product_list})
# def filterrate(request, a, b):
#     # Assuming 'Upload' is your model name
#     try:
#         upload = upload.objects.all()  # Retrieve the Upload instance appropriately
#
#     # Initialize 'd' to None or any appropriate default value
#         d = None
#
#     # Retrieve the price attribute from the upload instance
#         for i in upload:
#             print(i.price)
#         return HttpResponse('xvcs')
#     # price = upload.price
#     #
#     # if price > a:
#     #     if price < b:
#     #         d = price
#     #     else:
#     #         messages.error(request, "No product available")
#     #         return render(request, 'product.html')
#     #
#     except:
#         return render(request, 'product.html', )


# def filterrate(request, a, b):
#     # Assuming 'Upload' is your model name
#     try:
#         uploads = upload.objects.all()  # Retrieve all Upload instances
#
#         # Print prices of all uploads
#         for upload in uploads:
#             print(upload.price)
#
#         # Optionally, return an HTTP response
#         return HttpResponse('Prices printed successfully.')
#
#     except Upload.DoesNotExist:
#         # Handle the case where no Upload objects are found
#         return render(request, 'product.html')
#
#     except Exception as e:
#         # Handle other exceptions
#         print(e)
#         return render(request, 'product.html')



def filtercomp(request,a):
    if 'id' in request.session:
        print(a)
        d=upload.objects.filter(category=a)
        if d:
            return render(request,'filter_com_lap.html',{'t':d})
        else:
            messages.error(request, "No products available.")
            return render(request, 'filter_com_lap.html')

    else:
        return render(request,'login.html')
def ab(request):

    return render(request,'about.html')

def ihh(request):
    return render(request,'index.html')
def compindex(request):
    return render(request, 'myindex.html')
def nomail(request):
    return render(request, 'no_email.html')

def con(request):

    return render(request, 'contact.html')
def login(request):
    return render(request, 'login.html')
def dash(request):
    return render(request, 'dashbord.html')
def admin_template(request):
    return render(request, 'admin_template.html')
def what(request):
    return render(request, 'tables.html')
def pad(request):
    return render(request, 'profile_admin.html')
def sent_reply(request):
    if request.method == 'POST':
        a=request.POST['username']
        b=request.POST['product']
        d = request.POST['msg']

        if uslogin.objects.filter(username=a):
            c = uslogin.objects.get(username=a)
            print(c.email1)
            subject = 'rewiev products'
            message = d+' '+'for rewiev of product'+' '+b
            from_email = 'nijinsasi9040@gmail.com'  # Your Gmail address

            try:
                send_mail(subject, message, from_email, [c.email1], fail_silently=False)
                r='om'
                return redirect('/war')
                return r
            except Exception as e:
                return redirect('/error_email')
        else:
            return redirect('/nomail')
def table_admin(request):
    return render(request, 'tables_admin.html')
def error_email(request):
    return render(request,'error_email.html')
def war_email(request):
    return render(request,'war_email.html')
def admin_pay(request):
    return render(request,'admin_payment.html')

def l(request):
    return render(request, 'sucsess_pay.html')
def indexenter(request):
    t=upload.objects.all()
    return render(request, 'indexenter.html',{'t':t})
indexenter
def shop(request):
    if 'id' in request.session:
        v=upload.objects.all()
        return render(request, 'product.html',{'t':v})
    else:
        return render(request,'login.html')

def table_admin_dash(request):
    s = rating_comments.objects.all()

    o=uslogin.objects.all()

    if s:
        ratings = []
        for rating_comment in s:
            product_code = int(rating_comment.product_code)
            try:
            # Query to retrieve related upload object based on product_code
                upload_obj = upload.objects.get(product_code=product_code)
                rating = {
                    'comment': rating_comment.comment,
                    'username': rating_comment.username,
                    'brand': upload_obj.brand,
                    'model': upload_obj.model,
                    'rat_comment': rating_comment.product_rating,# Assuming there's a 'brand' field in the 'upload' model
                # Add other fields you need from the upload object
                }
                ratings.append(rating)
            except upload.DoesNotExist:
            # Handle the case where no matching upload object is found for the product_code
                print(f"No upload object found for product_code: {product_code}")
        k='no comments22'
        return render(request, 'tables_admin.html', {'s': ratings,'b':o,'k':k})
    else:
        ratings=''
        return render(request, 'tables_admin.html',{'s':ratings,'b':o})
    # s=rating_comments.objects.all()
    # rating=[]
    # for i in s:
    #     print(i.product_code)
    #     # print(i.comment)
    #     # print(i.product_code)
    #     h=upload.objects.filter(product_code=int(i.product_code))
    #     print(h.brand)
    # return render(request, 'tables_admin.html',{'s':s})
def delete_product(request,a):
    upload.objects.filter(product_code=a).delete()
    return redirect('/admin_profile')
def admin_profile_show(request):
    if 'admin' in request.session:
        name_admin = request.session['admin']
        r=upload.objects.all()
        return render(request, 'profile_admin.html',{'r':r})
    else:
        return redirect('/')

def signup(request):
    return render(request, 'signup.html')
def load_more(request):
    return render(request, 'login.html')
def indexok(request):
    return render(request, 'indexok.html')

def ty(request):
    return HttpResponse('hgvjhkj')
def update_total(request):
    if request.method == 'POST' and request.headers.get('x-requested-with') == 'XMLHttpRequest':
        quantity_str = request.POST.get('quantity')
        intu_str = request.POST.get('intu')
        print(quantity_str,'uyjh')
        print(intu_str, 'kjnkm.')

        # Check if quantity and intu are not None
        if quantity_str is not None and intu_str is not None:
            try:
                quantity = int(quantity_str)
                intu = int(intu_str)
                # Calculate total amount based on quantity (Replace this with your logic)
                total_amount =  intu * quantity
                return JsonResponse({'total_amount': total_amount})
            except ValueError:
                return JsonResponse({'error': 'Invalid quantity or intu value'}, status=400)
        else:
            return JsonResponse({'error': 'Quantity or intu missing from POST data'}, status=400)
    else:
        return JsonResponse({}, status=400)
def sign_up(request):
    return render(request, 'signup.html')
def add(request):
    return render(request, 'ad_ind.html')
def pin(request):
    return render(request, 'pin.html')

def delete_user(request,u):

    if uslogin.objects.filter(username=u):
        add_to_cart.objects.filter(username=u).delete()
        wishlist.objects.filter(username=u).delete()
        l=uslogin.objects.filter(username=u)
        l.delete()
        g=rating_comments.objects.filter(username=u).delete()
        return redirect(table_admin_dash)
    else:
        return redirect(table_admin_dash)
def home2(request):
    return render(request, 'home-02.html')
def lop(request):
    return render(request,'update.html')
def one(request):
    return render(request, 'product-detail.html')
def nextpage(request):
    return render(request, 'product.html')

def update_pas(request):
    if request.method=='POST':
        a=request.POST['username']
        b=request.POST['password']
        c=request.POST['password-confirm']
        # d=uslogin.objects.get(username=a)
        if uslogin.objects.filter(username=a):
            d = uslogin.objects.get(username=a)
            if b==c:
                pattern = r"^(?=.*\d)(?=.*[a-z])(?=.*[A-Z]).{8,}$"
                regex = re.compile(pattern)

                if regex.match(c):
                    s = uslogin.objects.filter(username=a)
                    s.update(password=c)
                    messages.info(request, 'password updated')
                    return redirect(login)
                else:
                    messages.info(request, 'password is not strong')
                    return redirect('/lop')
            else:
                messages.info(request, 'password not match')
                return redirect('/lop')
            # e = uslogin.objects.get(username=a,password=b)
            # if e:
            #     if e.password == b:

            #     else:
            #         messages.info(request, 'password not match')
            #         return redirect('/lop')
            # else:
            #     messages.info(request, 'this username not have this password')
            #     return redirect('/lop')
        else:
            messages.info(request, 'username not exist')
            return redirect('/lop')
    return render(request, '.html')
def shoping_cart(request):
    return render(request, 'shoping-cart.html')
def msg_update(request):
    if 'id' in request.session:
        if request.method == 'POST':
            a=request.POST['rating']
            b=request.POST['review']
            c=request.POST['pr_code1']
            user = request.session.get('id')
            update_com=rating_comments.objects.filter(username=user,product_code=c,)
            update_com.update(comment=b,product_rating=a)
            return redirect(hp,c)
    else:
        return render(request,'login.html')

def product(request):
    if 'id' in request.session:
        if request.method == 'GET':
            b=upload.objects.all()[4:14]
            print(b)
            # b='kdjfcnds'
            return render(request, 'product.html',{'t':b})
    else:
        return render(request,'login.html')
def latestlaptop(request):
    return HttpResponse('jhb')
def sign(request):
    if request.method == 'POST':
        a=request.POST['name']
        b=request.POST['username']
        ph=request.POST['ph']
        adr=request.POST['address']
        c=request.POST['password']
        d=request.POST['password-confirm']
        e=request.POST['email']
        f = request.FILES['image']
        y=uslogin.objects.filter(username=b)
        g=admin_total.objects.filter(name_admin=b)
        print(g)
        if uslogin.objects.filter(username=b).exists() or admin_total.objects.filter(name_admin=b).exists():
            messages.error(request, "username already taken")
            return render(request,'signup.html',)
        else:
            if uslogin.objects.filter(ph=ph).exists():
                messages.error(request, "phone number already taken")
                return render(request, 'signup.html', )
            else:
                if len(ph)>10 or len(ph)<10:
                    messages.error(request, "phone number should 10 ")
                    return render(request, 'signup.html', )
                else:
                    if uslogin.objects.filter(email1=e).exists():
                        messages.error(request, "email already taken")
                        return render(request, 'signup.html', )
                    else:
                        k=uslogin.objects.filter(password=c)
                        if k.exists() or c == 123:
                            messages.error(request, "password already taken")
                            return render(request, 'signup.html', )
                        else:
                            if c==d:
                                pattern = r"^(?=.*\d)(?=.*[a-z])(?=.*[A-Z]).{8,}$"
                                regex = re.compile(pattern)

                                if regex.match(c):
                                    z=uslogin.objects.create(name=a,username=b,password=c,passwordconfirm=d,email1=e,image=f,ph=ph,address=adr)
                                    z.save()
                                    request.session['username'] = b
                                    messages.info(request, 'sign up succsess')
                                    return render(request, 'login.html')
                                else:
                                    messages.info(request, 'password is not strong')
                                    return redirect('/sign up')
                            else:
                                messages.error(request, "both password is not same")
                                return render(request, 'signup.html', )
#
def pr(request):
    if 'id' in request.session:
        # if c:  # Using 'c' as the value of 'b'
        #     y = upload.objects.filter(price=c)
        #     return render(request, 'myindex.html', {'t': y})
        a = upload.objects.all()[:4]
        print(a)
        return render(request, 'myindex.html', {'t': a})
    elif 'admin' in request.session:
        print(request.session)
        return redirect(adminpage)
    else:
        a = upload.objects.all()[:4]
        print(a)
        return render(request, 'myindex.html', {'t': a})
# def pr(request):
#     if 'id' in request.session:
#         # Retrieve a set of products from the 'upload' model
#         products = upload.objects.all()[:12]
#
#         # Print the retrieved products (for debugging)
#         print(products)
#
#         # Render the 'another_template.html' template with the retrieved products
#         return render(request, 'shoping-cart.html', {'t': products})
#
#     else:
#         # If the user is not logged in, render the 'login.html' template
#         return render(request, 'login.html')
def adminpage(request):
    if 'admin' in request.session:
        uploads = uslogin.objects.all()
        products=upload.objects.all()
        u_data = userbuyproduct.objects.all()
        total_reva=admin_total.objects.all()
        for i in total_reva:
            pass
        yu_u=i.total_sales
        print(request.session['admin'])
        # y= admin_total.objects.get(name_admin=request.session['admin'])
        name_adm = admin_total.objects.filter(name_admin=request.session['admin'])
        o=[]
        for i in uploads:
            o.append(i)
        pri=len(o)
        k=[]
        for i in products:
            k.append(i)
        ltr=len(k)
        # for i in u_data:
        #     print(i.price_product)
        #     print(i.save_pr_addcart)
        #     name_adm.total_sales=name_adm.total_sales+i.price_product
        print(u_data)

        return render(request, 'admin_template.html',{'d':u_data,'g':name_adm,'pri':pri,'ltr':ltr,'ty':yu_u})
    else:
        # messages.error(request, "Unauthorized Access")
        return render(request, 'login.html')

def veryfy(request):
    if request.method == 'POST':
        a=request.POST['username']
        b=request.POST['password']
        # try:
        #     c=uslogin.objects.get(username=a)
        #     print(c)
        #
        #     if c.password == b:
        #         request.session['id'] =a
        #         return redirect(pr)
        #             # return render(request, 'product.html')
        #     else:
        #         return HttpResponse('wrong pass')
        #
        # except Exception:
        #     return HttpResponse('invalid user')
        if uslogin.objects.filter(username=a).exists():
            user = uslogin.objects.get(username=a)
            print(type(b),'jhbkj')
            if user.password == b:
                request.session['id'] = a
                return redirect(pr)
            else:
                messages.info(request, 'Incorrect Password')
                return render(request, 'login.html')
        elif User.objects.filter(username=a, is_superuser=True).first():
            admin = User.objects.get(username=a, is_superuser=True)
            if admin.check_password(b):
                request.session['admin'] = a
                return redirect(adminpage)
            else:
                messages.error(request, "Invalid Credentials")
                return render(request, 'login.html')
        else:
            messages.info(request, 'Invalid User')
            return render(request, 'login.html')
def fo(request):
    return render(request,'forgottenpassword.html')
def back(request):
    return render(request,'login.html')
def forgottenpassword(request):
    return render(request,'forgottenpassword.html')
def cancelord(request):
    if request.method == 'POST':
        user_id = request.session.get('id')
        a=request.POST['canceloder']
        if a:
            k='canceled'
            p = upload.objects.get(product_code=a)
            print(p)
            d=userbuyproduct.objects.filter(username=user_id,save_pr_addcart=p)
            d.update(status=k)
            return redirect('/myacc')
def profile(request):
    return render(request,'profile.html')
def mkl(request):
    return render(request,'kl.html')
def admin(request):
    return render(request,'adminpage.html')
def search(request):
    if 'id' in request.session:
        if request.method == 'POST':
            a=request.POST['search']
            e=upload.objects.filter(brand=a)


            if e.exists():
                return render(request,'product.html',{'t':e})
            elif upload.objects.filter(model=a):
                u=upload.objects.filter(model=a)
                return render(request, 'product.html', {'t': u})
            elif ' ' in a:
                split_string = a.split()
                before_space = split_string[0]
                after_space = split_string[1]
                print(before_space)
                print(after_space)
                # upload.objects.filter(brand=before_space) or upload.objects.filter(model=after_space)
                v=upload.objects.filter(brand=before_space,model=after_space)
                if v:
                    print(v)
                    return render(request, 'product.html', {'t': v})
                else:
                    messages.error(request, "No products available .")
                    return render(request, 'product.html')
            else:
                messages.error(request, "No products available .")
                return render(request, 'product.html')
    else:
        return render(request,'login.html')


def py(request):
    return render(request,'payment.html')
def fogotton(request):
    return render(request,'forgottenpass.html')

def adminpay(request,a,b,c,d):

    print(a,b,c,d)
    user_id = request.session.get('id')

    return render(request,'admin_payment.html',{'a':a,'b':b,'c':c,'d':d})

def doo(request):
    if request.method == 'POST':
        a = request.POST.get('email')
        try:
            c = uslogin.objects.get(email1=a)
        except uslogin.DoesNotExist as e:
            print("Exception:", e)
            messages.error(request, "user not exist")
            return render(request, 'forgottenpassword.html')
        random_number = random.randint(1000, 9999)
        # Update the OTP field with the random number
        c.otp = random_number
        c.save()
        print(random_number)
        # Store random_number in session
        request.session['random_number'] = random_number

        subject = 'Your OTP'
        message = f'Here is your random 4-digit number: {random_number}'
        from_email = 'nijinsasi9040@gmail.com'  # Your Gmail address

        try:
            send_mail(subject, message, from_email, [a], fail_silently=False)
            return render(request,'pin.html')
        except Exception as e:
            messages.error(request, "sending failed")
            return render(request, 'forgottenpassword.html')


    else:
        return HttpResponse('Method not allowed')



def mypin(request):
    if request.method == 'POST':
        a = request.POST.get('pin')

        try:
            c = uslogin.objects.get(otp=a)
        except uslogin.DoesNotExist:
            messages.error(request, "user not match")
            return render(request, 'forgottenpassword.html')

        # Retrieve random_number from session
        random_number = request.session.get('random_number')

        # Check if random_number exists and matches the input 'a'
        if str(random_number) == a:
            # If OTP matches, reset OTP to None
            c.otp = None
            c.save()
            return render(request,'update.html')
        else:
            return HttpResponse('OTP does not match or random number not found')

    else:
        return HttpResponse('Method not allowed')
def upload1(request):
    if request.method == 'POST':
        a=request.POST['brand']
        b = request.POST['model']
        c = request.POST['specs']
        d = int(request.POST['price'])
        e = request.FILES['image']
        f = request.FILES['image2']
        j = request.FILES['image3']
        g = int(request.POST['pr_code'])
        h = request.POST['category']

        if upload.objects.filter(product_code=g):
            i = 'product code exist'
            return render(request, 'dashbord.html', {'i': i})
        else:
        # date_obj = datetime.fromisoformat(date_str)
            g=upload.objects.create(brand=a, model= b,specs = c,price = d,image = e,product_code=g,created_at=datetime(2024, 4, 30, 12, 0, 0),category=h,secimg=f,thirdimg=j)
            g.save()
            h='do you want to add new itm'
            i='added successfully'
            return render(request,'dashbord.html',{'h':h,'i':i})
def additem(request):
    a = upload.objects.all()[:12]
    print(a)
    return render(request, 'myindex.html', {'t': a})


def dub(request):
    return render(request,'dub.html')
def admin_payment_form_real(request):
    if 'admin' in request.session:
        print('jhgvvhbjhgjhjhbv')
        if request.method == 'POST':
            print('hfcjhghkfjygjyg')
            token = request.POST.get('stripeToken')
            total_fees = request.POST.get('totalrs')
            usero = request.POST.get('user')
            product_code = request.POST.get('product_code')
            hj=upload.objects.get(product_code=product_code)
            h=userbuyproduct.objects.filter(username=usero,save_pr_addcart=hj)
            puj = 'nijin'
            ad=admin_total.objects.get(name_admin=puj)
            ad.total_sales -= int(total_fees)
            ad.save()
            a=uslogin.objects.get(username=usero)
            print(a.email1)



            # total_fees = Cart.objects.filter(usermail=request.session['tid']).aggregate(total_fees=Sum('fees'))[
            #     'total_fees']
            # total_fees = int(total_fees * 100)
            # Process the payment using Stripe API
            try:
                stripe.api_key ='PLACEHOLDER_KEY'
                source = stripe.Source.create(
                    type="card",
                    token=token
                )

                # Use the source object for payment
                payment_intent = stripe.PaymentIntent.create(
                    amount=total_fees,  # Amount in cents
                    currency="inr",
                    source=source.id,  # Use the source ID here
                    description="Example Payment"
                )
                mo=userbuyproduct.objects.filter()
                print('uyguguygkhgklhbkj')
                h.delete()



            except stripe.error.CardError as e:
                # Payment failed
                print('jygkjhk')
                error_message = str(e)
                return HttpResponse("Error: " + error_message)

            subject = 'refund sucsess'
            message =  'refund of  product' + ' ' + str(hj.brand+hj.model)+' '+'rs'+'.'+str(total_fees)+' '+'sucsess'+' '+'if any payment issue please sent a mail '+' '+'nijinsasi9040@gmail.com'
            from_email = 'nijinsasi9040@gmail.com'  # Your Gmail address

            try:
                send_mail(subject, message, from_email, [a.email1], fail_silently=False)
                r = 'om'
                return render(request, 'pay_admin.html')

            except Exception as e:
                return redirect('/error_email')
    else:
        return HttpResponse('juygkjh')

def update_user(request,a):
    if 'id' in request.session:
        print(a)
        g=uslogin.objects.filter(username=a)
        return render(request,'update_user.html',{'a':g})
    else:
        return render(request, 'login.html')
# def update_profile(request):
#     if 'id' in request.session:
#         if request.method == 'POST':
#             a=request.POST['name']
#             b=request.POST['username']
#             c=request.POST['email']
#             # d=request.FILES['image']
#             e=int(request.POST['ph'])
#             f=uslogin.objects.filter(username=b)
#             if f.exists():
#                 return HttpResponse('userexis')
#             else:
#                 g=uslogin.objects.filter(email1=b)
#                 if g:
#                     return HttpResponse('emailex')
#                 else:
#                     h = uslogin.objects.filter(ph=e)
#                     if h:
#                         return HttpResponse('phex')
#                     else:
#                         iu=len(str(e))
#                         if iu >10 or iu <10:
#                             return HttpResponse('ph not strong')
#                         else:
#                             s = uslogin.objects.filter(username=a, email1=b)
#                             s.update(username=a, email1=b, ph=e, name=a).save()
#                             return HttpResponse('up suc')
#
#
#     else:
#         return render(request,'login.html')
def update_profile(request):
    if 'id' in request.session:
        if request.method == 'POST':
            name = request.POST.get('name', '')
            username = request.POST.get('username', '')
            address = request.POST.get('address', '')

            email = request.POST.get('email', '')
            image = request.FILES.get('image')

            phone = request.POST.get('ph', '')
            user_id = request.session.get('id')
            if len(phone)>10 or len(phone)<10:
                messages.error(request, "phone number should be 10 number.")
                return redirect(update_user,user_id)
            if username == user_id:
                pass
            else:
                if uslogin.objects.filter(username=user_id):
                    messages.error(request, "username already exist.")
                    return redirect(update_user, user_id)
            if uslogin.objects.filter(username=user_id):
                a = uslogin.objects.get(username=user_id)
                a.username = username
                a.name = name
                a.ph=phone
                a.email1=email
                a.address=address

                a.save()
                if image:
                    a.image=image
                    a.save()

            if userbuyproduct.objects.filter(username=username):
                b = userbuyproduct.objects.filter(username=username)
                b.update(username=username)

                
            if add_to_cart.objects.filter(username=username):
                b = add_to_cart.objects.filter(username=username)
                b.update(username=username)


            if rating_comments.objects.filter(username=username):
                b = rating_comments.objects.filter(username=username)
                b.update(username=username)


            if wishlist.objects.filter(username=username):
                b = wishlist.objects.filter(username=username)
                b.update(username=username)
            messages.info(request, 'user info updated')
            return redirect(logout)
            # return HttpResponse('hjgfjygh')



    else:
        return render(request, 'login.html')

def prof(request):
    return render(request,'myprofile.html')
def fil(request):
    return render(request,'fil.html')

def filt(request,a):
    if 'id' in request.session:
        today = datetime.now().date()
        print(today)
        # a=upload.objects.filter(created_at=today)

        products = upload.objects.filter(category=a).order_by('-created_at')
        print(products)
        return render(request,'fil.html',{'a':products})
        # start_of_day = datetime.combine(today, datetime.min.time())
        # end_of_day = datetime.combine(today, datetime.max.time())
        #
        # # Filter uploads created within today
        # uploads_today = upload.objects.filter(created_at__range=(start_of_day, end_of_day))

        # Render the template with the filtered uploads
        # return render(request, 'fil.html', {'uploads_today': uploads_today})
    else:
        return render(request,'login.html')
def myacc(request):
    if 'id' in request.session:
        user_id = request.session.get('id')
        cart_items = add_to_cart.objects.filter(username=user_id)
        print(cart_items)
        for i in cart_items:
            print(i.add_cart.brand)
        wish_items = wishlist.objects.filter(username=user_id)
        user_buy=userbuyproduct.objects.filter(username=user_id)
        pr=uslogin.objects.filter(username=user_id)
        messages= "No cart items  available ."
        msg_wish="No wish items  available ."
        buypro="nothing buy"
        return render(request, 'myprofile.html', {'p': pr, 'cart_items': cart_items, 'wish_items': wish_items,'c':messages,'wish':msg_wish,'user_buy':user_buy,'buypro':buypro})
    else:
        return render(request, 'login.html')
def hp(request,a):
    if 'id' in request.session:
        pr_id = a
        print(pr_id)
        a = upload.objects.filter(product_code=pr_id)
        user_id = request.session.get('id')
        if rating_comments.objects.filter(product_code=pr_id):
            ol=rating_comments.objects.filter(product_code=pr_id)
            w=[]
            for i in ol:
                print(i.comment)
                w.append(i)
            print(w)

            if rating_comments.objects.filter(username=user_id):
                u='ok'
                return render(request, 'product-detail.html', {'t': a,'w':w,'u':u})
            else:
                u=''
                return render(request, 'product-detail.html', {'t': a, 'w': w, 'u':u})
        else:

            return render(request, 'product-detail.html', {'t': a})
    else:
        return render(request,'login.html')

def lg(request):
    return HttpResponse('lg')
# def buyadd(request):
#     if request.method == 'POST':
#         a = request.POST.get('brand')
#         b = request.POST.get('model')
#
#         try:
#             # Check if the product exists
#             c = upload.objects.get(brand=a, model=b)
#         except upload.DoesNotExist:
#             raise Http404("Upload does not exist")
#
#         # Check if the item is already in the cart
#         existing_cart_item = add_to_cart.objects.filter(add_cart=c, user=request.user).first()
#
#         if request.user.is_authenticated:
#             # Get the current logged-in user
#             user_name = request.user.username
#
#             # Retrieve the user
#             try:
#                 d = uslogin.objects.get(username=user_name)
#             except uslogin.DoesNotExist:
#                 raise Http404("User does not exist")
#
#             if existing_cart_item:
#                 # If the item is in the cart, increase quantity
#                 existing_cart_item.quantity += 1
#                 existing_cart_item.save()
#             else:
#                 # If not in cart, create a new cart item for the user
#                 add_to_cart.objects.create(add_cart=c, user=request.user)
#
#             # Get all cart items for the user
#             cart_items = add_to_cart.objects.filter(user=request.user)
#             return render(request, 'dub.html', {'t': cart_items})
#
#     # Handle cases where method is not POST or user is not authenticated
#     return render(request, 'some_template.html')

# def buyadd(request):
#     if request.method == 'POST':
#         a=request.POST['brand']
#         b = request.POST['model']
#
#         try:
#             c=upload.objects.get(brand=a,model=b)
#         except upload.DoesNotExist:
#             raise Http404("Upload does not exist")
#         existing_cart_item = add_to_cart.objects.filter(add_cart__brand=a,add_cart__model=b,us).first()
#
#         # request.session['user_email'] = email
#
#         user = request.session.get('id')
#         d=uslogin.objects.get(username=user)
#         print(user+'67')
#
#         if existing_cart_item:
#             existing_cart_item.quantity += 1
#             existing_cart_item.save()
#         else:
#             d=add_to_cart.objects.create(add_cart=c,username=user)
#             d.save()
#         e=add_to_cart.objects.filter(username=user)
#                 # print(e)
#         return render(request,'dub.html',{'t':e})
# def buyadd(request):
#     if request.method == 'POST':
#         # Get brand and model from POST data
#         brand = request.POST.get('brand')
#         model = request.POST.get('model')
#
#         if not brand or not model:
#             # Handle the case where brand or model is missing
#             return HttpResponse("Brand or Model is missing.", status=400)
#
#         try:
#             # Get the upload object
#             c = upload.objects.get(brand=brand, model=model)
#         except upload.DoesNotExist:
#             raise Http404("Upload does not exist")
#         user_id = request.session.get('id')
#         existing_cart_item = add_to_cart.objects.filter(username=user_id,add_cart__model=model,add_cart__brand=brand).first()
#         if existing_cart_item:
#             # If item exists, increment quantity
#             existing_cart_item.quantity += 1
#             existing_cart_item.save()
#             cart_items = add_to_cart.objects.filter(username=user_id)
#             return render(request, 'shoping-cart.html', {'t': cart_items})
#         else:
#             # If item doesn't exist, create a new entry
#             if 'kd' in request.session:
#                 add_to_cart.objects.filter(username=user_id, add_cart__model=model, add_cart__brand=brand).delete()
#                 return HttpResponse('delete')
#             else:
#                 new_cart_item = add_to_cart.objects.create(add_cart=c, username=user_id).save()
#                 cart_items = add_to_cart.objects.filter(username=user_id)
#             return render(request, 'shoping-cart.html', {'t': cart_items})
#         # Get all cart items for the user
#
#
#
#
# def delete(request):
#     if request.method == 'POST':
#         # Get brand and model from POST data
#         brand = request.POST.get('brand')
#         model = request.POST.get('model')
#
#         if not brand or not model:
#             # Handle the case where brand or model is missing
#             return HttpResponse("Brand or Model is missing.", status=400)
#
#         user_id = request.session.get('id')
#
#         # Delete the cart item based on brand, model, and user ID
#         # add_to_cart.objects.filter(username=user_id, add_cart__model=model, add_cart__brand=brand).delete()
#         request.session['kd'] = model
#         return redirect(buyadd)
#         # Redirect to shopping cart page after deletion
#
#
#     else:
#         # Handle unsupported HTTP methods
#         return HttpResponse("Method not allowed")
# def buyadd(request):
#     if request.method == 'POST':
#         # Get brand and model from POST data
#         pr_id = request.POST['pr_code']
#         brand = request.POST['brand']
#         model = request.POST['model']
#         print(pr_id)
#         user_id = request.session.get('id')
#         print(user_id)
#         product=upload.objects.get(product_code=pr_id)
#         check=add_to_cart.objects.filter(add_cart__brand=brand,add_cart__model=model,product_code=pr_id)
#         if check:
#             check.quantity += 1
#             check.save()
#         else:
#             add_to_cart(username=user_id,add_cart=product).save()
#         return redirect("/cart")
# def buyadd(request):
#     if request.method == 'POST':
#         # Validate data
#         pr_id = request.POST.get('pr_code')
#         brand = request.POST.get('brand')
#         model = request.POST.get('model')
#         price = request.POST.get('price')
#         print(price,'sdfcsed')
#
#         if not (pr_id and brand and model and price):
#             # Handle missing data, return an error response or redirect
#             return redirect("/error")  # Redirect to an error page
#
#         # Check if the user is logged in
#         user_id = request.session.get('id')
#         if not user_id:
#             return redirect("/login")  # Redirect to login page
#
#         # Retrieve the product from the database or return an error page
#         try:
#             product = upload.objects.get(product_code=pr_id)
#         except upload.DoesNotExist:
#             return redirect("/error")  # Redirect to an error page
#
#         # Create or get the cart item
#         cart_item, created = add_to_cart.objects.get_or_create(username=user_id, add_cart=product)
#
#         # Set the price for the cart item
#         cart_item.pricecart = price
#         cart_item.save()
#
#         return redirect("/cart")


def buyadd(request):
    if request.method == 'POST':
        # Validate data and handle potential errors
        pr_id = request.POST.get('pr_code')
        brand = request.POST.get('brand')
        model = request.POST.get('model')
        price = request.POST.get('price')
        price = request.POST.get('price')
        if not pr_id or not brand or not model:
            # Handle missing data, return an error response or redirect
            return redirect("/error")  # Redirect to an error page

        user_id = request.session.get('id')
        if not user_id:
            # Handle case where user is not logged in
            return redirect("/login")  # Redirect to login page


        product = upload.objects.get(product_code=pr_id)
         # Redirect to an error page

        # Check if the item already exists in the cart
        cart_item, created = add_to_cart.objects.get_or_create(username=user_id, add_cart=product)
        # cart_item.pricecart = price
        # cart_item.save()

        if not created:

            # If the item exists, increment its quantity
            if cart_item.quantity:
                print('kkkkkkk')
                pass
            else:
                cart_item.quantity += 1
                cart_item.save()
                print('pkll')
                # cart_item.pricecart=price
                # cart_item.save()

            return redirect("/cart")
        else:
            cart_item.pricecart=price
            cart_item.save()
            print('oijiuhuyguyguy')
            return redirect("/cart")
        # Redirect to the cart page after adding the item
# def show_cart(request):
#     user=request.session.get('id')
#     cart=add_to_cart.objects.filter(username=user)
#     return render(request,'shoping-cart.html',{'t':cart})

def show_cart(request):
    # Get the current user's ID from the session
    if 'id' in request.session:
        user_id = request.session.get('id')

        # Check if user is logged in
        if not user_id:
            return redirect("/login")  # Redirect to login page if not logged in

        # Fetch cart items associated with the current user
        cart_items = add_to_cart.objects.filter(username=user_id)


        c=0
        for i in cart_items:
            print(i.pricecart)
            c = c + i.pricecart
            g = i.pricecart
        print(c,'dkjfs')
            # if c == 0:
            #     c = i.quantity * i.pricecart
            #     print('09989')
            # print(c, 'htdjyhgkilijljloj;ok688')
        m='ok'
        # print(c)
        # Render the 'shoping-cart.html' template with cart items as context
        return render(request, 'shoping-cart.html', {'t': cart_items,'j':c})
    else:
        return render(request,'login.html')
def wish(request,i):
    if 'id' in request.session:
        product = upload.objects.get(product_code=i)
        user_id = request.session.get('id')
        wish, created = wishlist.objects.get_or_create(username=user_id, add_wish_list=product)
        if not created:
            return redirect("/show_wish")
        else:
            return redirect("/show_wish")
    else:
        return render(request, 'login.html')
def show_wish(request):
    if 'id' in request.session:
    # Get the current user's ID from the session
        user_id = request.session.get('id')

        # Check if user is logged in
        if not user_id:
            return redirect("/login")  # Redirect to login page if not logged in

        # Fetch cart items associated with the current user
        wish_items = wishlist.objects.filter(username=user_id)
        return render(request,'kl.html',{'t':wish_items})
    else:
        return render(request,'login.html')
    # return render(request, 'shoping-cart.html', {'t': cart_items, 'j': c})
def deletewish(request):
    if request.method == 'POST':
        # pr_id = request.POST.get('pr_code')
        pr_id= request.POST.get('pr_code')
        print(pr_id)
        user_id = request.session.get('id')
        print(user_id)
        p=upload.objects.get(product_code=pr_id)
        print(p)
        cart=wishlist.objects.get(add_wish_list=p,username=user_id).delete()
        # print(cart)
        user = request.session.get('id')
        cart = add_to_cart.objects.filter(username=user)
        # return HttpResponse('oo')
        # # print(cart)
        return redirect("/show_wish")
# def delete(request):
#     if request.method == 'POST':
#         # Get all product codes from the POST data
#         product_codes = []
#         for key, value in request.POST.items():
#             if key.startswith('pr_code_'):
#                 product_codes.append(value)
#
#         # Now you have a list of all product codes
#         # Do whatever you need to do with them, such as deleting items from the cart
#
#         # Example: Deleting items from the cart
#         user_id = request.session.get('id')
#         for pr_code in product_codes:
#             try:
#                 # Assuming upload and add_to_cart models are properly defined
#                 product = upload.objects.get(product_code=pr_code)
#                 cart_entry = add_to_cart.objects.get(add_cart=product, username=user_id)
#                 cart_entry.delete()
#             except upload.DoesNotExist:
#                 # Handle the case where the product does not exist
#                 pass
#             except add_to_cart.DoesNotExist:
#                 # Handle the case where the cart entry does not exist
#                 pass
#
#         # Redirect the user to the cart page or wherever you want
#         return redirect("/cart")


def delete(request):
    if request.method == 'POST':
        # pr_id = request.POST.get('pr_code')
        pr_id= request.POST.get('pr_code')
        print(pr_id)
        user_id = request.session.get('id')
        print(user_id)
        p=upload.objects.get(product_code=pr_id)
        print(p)
        cart=add_to_cart.objects.get(add_cart=p,username=user_id).delete()
        # print(cart)
        user = request.session.get('id')
        cart = add_to_cart.objects.filter(username=user)
        # return HttpResponse('oo')
        # # print(cart)
        return redirect("/cart")
    # if request.method == 'POST':
    #     # Get brand and model from POST data
    #     brand = request.POST.get('brand')
    #     model = request.POST.get('model')
    #
    #     if not brand or not model:
    #         # Handle the case where brand or model is missing
    #         return HttpResponse("Brand or Model is missing.", status=400)
    #
    #     user_id = request.session.get('id')
    #
    #     # Set session variable 'kd' to mark the item for deletion
    #     request.session['kd'] = model
    #
    #     # Redirect to buyadd view to process the deletion
    #     return redirect('buyadd')
    #
    # else:
    #     # Handle unsupported HTTP methods
    #     return HttpResponse("Method not allowed")

# def delete(request):
#     if request.method == 'POST':
#         # Get brand and model from POST data
#         brand = request.POST.get('brand')
#         model = request.POST.get('model')
#
#         if not brand or not model:
#             # Handle the case where brand or model is missing
#             return HttpResponse("Brand or Model is missing.", status=400)
#
#         user_id = request.session.get('id')
#
#         # Set session variable 'kd' to mark the item for deletion
#         request.session['kd'] = model
#
#         # Redirect to buyadd view to process the deletion
#         return redirect(buyadd)
#
#     else:
#         # Handle unsupported HTTP methods
#         return HttpResponse("Method not allowed")
#
# def buyadd(request):
#     if request.method == 'POST':
#         # Get brand and model from POST data
#         brand = request.POST.get('brand')
#         model = request.POST.get('model')
#
#         if not brand or not model:
#             # Handle the case where brand or model is missing
#             return HttpResponse("Brand or Model is missing.", status=400)
#
#         user_id = request.session.get('id')
#
#         # Check if 'kd' session variable exists
#         if 'kd' in request.session:
#             # If 'kd' session variable exists, delete the corresponding item from the cart
#             kd_model = request.session.pop('kd')
#             add_to_cart.objects.filter(username=user_id, add_cart__model=kd_model).delete()
#             return HttpResponse(f"Item with model '{kd_model}' deleted")
#         else:
#
#             try:
#             # Get the upload object
#              c = upload.objects.get(brand=brand, model=model)
#             except upload.DoesNotExist:
#                 raise Http404("Upload does not exist")
#
#             existing_cart_item = add_to_cart.objects.filter(username=user_id, add_cart__model=model, add_cart__brand=brand).first()
#
#             if existing_cart_item:
#             # If item exists, increment quantity
#                 existing_cart_item.quantity += 1
#                 existing_cart_item.save()
#             else:
#             # If item doesn't exist, create a new entry
#                 add_to_cart.objects.create(add_cart=c, username=user_id)
#
#         # Retrieve the updated cart items and render the shopping cart page
#             cart_items = add_to_cart.objects.filter(username=user_id)
#             return render(request, 'shoping-cart.html', {'t': cart_items})
#
#     else:
#         # Handle unsupported HTTP methods
#         return HttpResponse("Method not allowed")
def adout(request):
    if 'admin' in request.session:
        request.session.flush()
        return redirect(pr)
    else:
        return redirect('/')
def logout(request):
    if 'id' in request.session:
        request.session.flush()
        return redirect(login)
    else:
        return redirect('/')
def plus(request,c):
    user_id = request.session.get('id')
    pr_id=c
    print(user_id)
    print(pr_id)
    p = upload.objects.get(product_code=pr_id)
    print(p)
    cart = add_to_cart.objects.get(add_cart=p, username=user_id)
    print(cart)
    if cart.quantity > 0:
        print('iiii')
        cart.quantity += 1
        cart.save()
        cart.pricecart = p.price * cart.quantity
        cart.save()
        return redirect("/cart")
    else:
        return HttpResponse('ikjihhjhjbhjb')


def women(request):
    women=request.POST['women']
    pr=upload.objects.filter(model=women)
    user_id = request.session.get('id')
    s=upload.objects.get(user_id)
    return render(request,'myindex.html',{'t':pr,'s':s})
def logocart(request):
    # if request.method == 'POST':
    user_id = request.session.get('id')
    d=add_to_cart.objects.filter(username=user_id)
    # return HttpResponse('oooo')
    return render(request,'myindex.html',{'d':d})
    # Get the current user's ID from the session
    # user_id = request.session.get('id')
    #
    # # Check if user is logged in
    # if not user_id:
    #     return redirect("/login")  # Redirect to login page if not logged in
    #
    # # Fetch cart items associated with the current user
    # cart_items = add_to_cart.objects.filter(username=user_id)
    #
    # c = 0
    # for i in cart_items:
    #     print(i.pricecart)
    #     c = c + i.pricecart
    #     g = i.pricecart
    # print(c, 'dkjfs')
    # # if c == 0:
    # #     c = i.quantity * i.pricecart
    # #     print('09989')
    # # print(c, 'htdjyhgkilijljloj;ok688')
    # m = 'ok'
    # # print(c)
    # # Render the 'shoping-cart.html' template with cart items as context
    # return render(request, 'shoping-cart.html', {'t': cart_items, 'j': c})

def total(request):
    if request.method == 'GET':
        user_id = request.session.get('id')
        print(user_id)
        to=add_to_cart.objects.filter(username=user_id)
        for i in to:
            print(i.pricecart)
            # print(i.pricecart)
            # c=g+i.pricecart
            # g=i.pricecart
            # print(g,'uuuugfdvnldkmcldskmcslkmcs;lmcs;lmcs;kcms;kdcmdlkrvlriknv,dmvld')
        c='ok'
        return render(request,'shoping-cart.html',{'j':c})
def minus(request,c):
    user_id = request.session.get('id')
    pr_id=c
    print(user_id)
    print(pr_id)
    p = upload.objects.get(product_code=pr_id)
    print(p)
    cart = add_to_cart.objects.get(add_cart=p, username=user_id)
    print(cart)
    if cart.quantity > 1:
        print('iiii')
        cart.quantity -= 1
        cart.save()
        cart.pricecart = p.price * cart.quantity
        cart.save()
        return redirect("/cart")
    else:
        return redirect("/cart")
def msg_rewev(request):
    if request.method == 'POST':
        a=request.POST['rating']
        print(a)
        b = request.POST['review']
        print(b)
        c = request.POST['pr_code1']
        print(c)

        user_id = request.session.get('id')
        d=rating_comments.objects.create(comment=b,username=user_id,product_code=c,product_rating=a)
        d.save()
        return redirect(hp,c)
def paymenthtml(request):
    if request.method == 'POST':
        total_fees = int(request.POST.get('totalrs'))
        user_id = request.session.get('id')
        c=request.POST.get('bubj')

        address=uslogin.objects.get(username=user_id)
        if c:
            return render(request,'payment.html',{'t':total_fees,'m':c,'address':address.address})
        else:

            return render(request, 'payment.html', {'t': total_fees,'address':address.address})



def payment(request):
    if 'id' in request.session:
        if request.method == 'POST':
            token = request.POST.get('stripeToken')
            bubj = request.POST.get('bubj')
            total_fees = request.POST.get('totalrs')
            address=request.POST.get('address')
            booked=request.POST.get('booked')
            name_on_card=request.POST.get('name_on_card')
            # total_fees = Cart.objects.filter(usermail=request.session['tid']).aggregate(total_fees=Sum('fees'))[
            #     'total_fees']
            # total_fees = int(total_fees * 100)
            # Process the payment using Stripe API
            try:
                stripe.api_key ='PLACEHOLDER_KEY'
                source = stripe.Source.create(
                    type="card",
                    token=token
                )

                # Use the source object for payment
                payment_intent = stripe.PaymentIntent.create(
                    amount=total_fees,  # Amount in cents
                    currency="inr",
                    source=source.id,  # Use the source ID here
                    description="Example Payment"
                )

                user_id = request.session.get('id')
                yu=uslogin.objects.filter(username=user_id)

                if user_id:
                    if bubj:
                        yu=upload.objects.get(product_code=bubj)
                        user_product = userbuyproduct.objects.filter(username=user_id)
                        for ml in user_product:
                            print(ml.save_pr_addcart.brand)
                            print(ml.price_product)
                            print(ml.quantity)
                        try:
                            print(yu,upload.objects.get(product_code=bubj))
                            user_product = userbuyproduct.objects.get(username=user_id,save_pr_addcart=yu)
                            # user_product.save_pr_addcart +=yu
                            user_product.price_product += int(total_fees)
                            print('wljeflskrcfe')
                            user_product.quantity += 1
                            user_product.save()

                        except userbuyproduct.DoesNotExist:
                            new_user_product = userbuyproduct.objects.create(username=user_id,
                                                                             save_pr_addcart=yu,
                                                                             price_product=total_fees,
                                                                             quantity=1,address=address,status=booked,card_name=name_on_card)

                            print('sldks;ked')
                            new_user_product.save()
                            try:

                                hj = 'nijin'
                                nj = admin_total.objects.get(name_admin=hj)
                                # Check if total_sales is already set
                                if nj.total_sales:
                                    nj.total_sales += int(total_fees)  # Assuming total_fees is defined somewhere
                                else:
                                    nj.total_sales = int(total_fees)
                                nj.save()  # Save the changes to the admin_total object
                                print(nj.total_sales)  # For debugging purposes, print total_sales
                            except admin_total.DoesNotExist:
                                # If admin_total object doesn't exist for the user, create a new one

                                nj = admin_total.objects.create(name_admin='nijin', total_sales=int(total_fees))
                                print(nj.total_sales)
                        # try:
                        #     user_product = userbuyproduct.objects.get(username=user_id,
                        #                                               save_pr_addcart=cart_item.add_cart)
                        #     user_product.price_product += cart_item.pricecart
                        #     user_product.quantity += cart_item.quantity
                        #     user_product.save()  # Save the changes to the userbuyproduct object
                        # except userbuyproduct.DoesNotExist:
                        #
                            # new_user_product = userbuyproduct.objects.create(username=user_id,
                            #                                                  save_pr_addcart=cart_item.add_cart,
                            #                                                  price_product=cart_item.pricecart,
                            #                                                  quantity=cart_item.quantity)
                        #     new_user_product.save()
                    else:
                        cartdata = add_to_cart.objects.filter(username=user_id)
                        print('sdckjdckdsjcksjcnksjdcnkldskncldskmcsvcdds')

                        for cart_item in cartdata:
                            print(cart_item.username)
                            print(cart_item.add_cart,'sdcsddssdcdc2312312323')
                            try:
                                user_product = userbuyproduct.objects.get(username=user_id,save_pr_addcart=cart_item.add_cart)
                                user_product.price_product += cart_item.pricecart
                                user_product.quantity+=cart_item.quantity
                                user_product.save()  # Save the changes to the userbuyproduct object
                            except userbuyproduct.DoesNotExist:

                                new_user_product = userbuyproduct.objects.create(username=user_id,
                                                                                 save_pr_addcart=cart_item.add_cart,price_product=cart_item.pricecart,quantity=cart_item.quantity,address=address,status=booked,card_name=name_on_card)
                                new_user_product.save()
                        try:


                            hj='nijin'
                            nj = admin_total.objects.get(name_admin=hj)
                            # Check if total_sales is already set
                            if nj.total_sales:
                                nj.total_sales += int(total_fees)  # Assuming total_fees is defined somewhere
                            else:
                                nj.total_sales = int(total_fees)
                            nj.save()  # Save the changes to the admin_total object
                            print(nj.total_sales)  # For debugging purposes, print total_sales
                        except admin_total.DoesNotExist:
                            # If admin_total object doesn't exist for the user, create a new one

                            nj = admin_total.objects.create(name_admin='nijin', total_sales=int(total_fees))
                            print(nj.total_sales)
                    k=add_to_cart.objects.filter(username=user_id)
                    k.delete()


                        # print(userbuyproduct.objects.filter(save_pr_addcart=i.add_cart))
                        # admin_total.objects.create(name_admin=user_id)
                        # nj = admin_total.objects.get(name_admin=user_id)

                        # if existing_product:
                        #     # If the product exists, update its price_product attribute
                        #     existing_product.price_product += int(total_fees)
                        #     existing_product.save()
                        #
                        #     # Update total sales for admin
                        #     # nj = admin_total.objects.get(name_admin=user_id)
                        #     nj = admin_total.objects.get(name_admin=user_id)
                        #     nj.total_sales += int(total_fees)
                        #     nj.save()
                        # else:
                        #     # Create new userbuyproduct object
                        #     userbuyproduct.objects.create(
                        #         save_pr_addcart=i.add_cart,
                        #         quantity=i.quantity,
                        #         username=i.username,
                        #         price_product=int(total_fees)
                        #     )
                        #
                        #     # Update total sales for admin using the same user_id obtained earlier
                        #     nj = admin_total.objects.get(name_admin=user_id)
                        #     nj.total_sales += int(total_fees)
                        #     nj.save()

                    # Redirect to a success page or return a success response after processing all cart items

                    return redirect('/lm')
            except stripe.error.CardError as e:
                # Payment failed
                error_message = str(e)
                return HttpResponse("Error: " + error_message)
    else:
        return redirect('/')
# ---------------------------------------------------------------------
# for cart_item in cartdata:
            #     existing_product = buyProduct.objects.filter(
            #         img=cart_item.add_cart.image,
            #         username=cart_item.username,
            #         model=cart_item.add_cart.brand + '/' + cart_item.add_cart.model,
            #     ).first()
            #
            #     if existing_product:
            #         existing_product.times_buy += 1
            #         existing_product.total_price += cart_item.pricecart
            #         existing_product.save()
            #     else:
            #         buyProduct.objects.create(
            #             img=cart_item.add_cart.image,
            #             username=cart_item.username,
            #             model=cart_item.add_cart.brand + '/' + cart_item.add_cart.model,
            #             total_price=cart_item.pricecart
            #         )
            #
            # # Once all products are processed, you can clear the user's cart
            # cartdata.delete()