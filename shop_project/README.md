# Online Shop — საკურსო პროექტი (Django + MySQL + DRF)

ეს არის მზა პროექტი, რომელიც აკმაყოფილებს დავალების ყველა სავალდებულო მოთხოვნას (1-21 პუნქტი და Checklist). ქვემოთ ნაბიჯ-ნაბიჯ არის აღწერილი, როგორ გაუშვათ, შეამოწმოთ და როგორ წარადგინოთ.

## რა არის დანერგილი — თემა: Online Shop

| მოთხოვნა | სად არის გამოყენებული |
|---|---|
| Django Project + App | `shop_project/`, `shop/` |
| MySQL + ORM | `shop_project/settings.py` → `DATABASES`, `shop/views.py` |
| 4 Model + კავშირები | `shop/models.py`: `Category → Product → OrderItem ← Order` |
| Migrations | ავტომატურად გენერირდება `makemigrations`-ით |
| CRUD | `shop/views.py` (Product create/update/delete/list/detail) |
| Templates + inheritance | `shop/templates/shop/base.html` + `{% extends %}` |
| Bootstrap | `base.html`-ში CDN-ით ჩართული |
| GET/POST | ყველა ფორმა და სია |
| Authentication | `shop/views.py` (`register`), `shop/urls.py` (`login`, `logout`, password reset) |
| Access Control | `@login_required` დეკორატორები |
| Pagination | `Paginator` — პროდუქტების და შეკვეთების სიებში |
| Django Admin | `shop/admin.py` |
| DRF + Serializer + ViewSet | `shop/serializers.py`, `shop/api_views.py`, `shop/api_urls.py` |
| API CRUD + Validation | `/api/products/`, `ProductSerializer.validate_price` |

---

## ნაბიჯი 1 — გარემოს მომზადება

1. დარწმუნდით, რომ გაქვთ Python 3.10+ დაინსტალირებული.
2. შექმენით ვირტუალური გარემო და გაააქტიურეთ:

```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate
```

3. დააინსტალირეთ საჭირო პაკეტები:

```bash
pip install -r requirements.txt
```

> **შენიშვნა (Windows-ზე `mysqlclient` პრობლემები):** თუ `mysqlclient`-ის დაყენება გაგიჭირდებათ, დააინსტალირეთ "Microsoft C++ Build Tools" ან გამოიყენეთ alternative: `pip install mysqlclient` წინასწარ აწყობილი wheel-ით, ან დროებით `pip install pymysql` და `shop_project/__init__.py`-ში დაამატეთ:
> ```python
> import pymysql
> pymysql.install_as_MySQLdb()
> ```

---

## ნაბიჯი 2 — MySQL ბაზის შექმნა

შედით MySQL-ში და შექმენით ბაზა:

```sql
CREATE DATABASE shop_db CHARACTER SET utf8mb4;
```

შემდეგ დააყენეთ environment variables (ან პირდაპირ შეცვალეთ `settings.py`-ში `DATABASES`):

```bash
# macOS/Linux
export DB_NAME=shop_db
export DB_USER=root
export DB_PASSWORD=თქვენი_პაროლი
export DB_HOST=localhost
export DB_PORT=3306

# Windows (PowerShell)
$env:DB_NAME="shop_db"
$env:DB_USER="root"
$env:DB_PASSWORD="თქვენი_პაროლი"
```

> სწრაფი ტესტირებისთვის (თუ MySQL ჯერ არ გაქვთ გამართული) შეგიძლიათ დროებით გამოიყენოთ SQLite — ამისთვის `settings.py`-ში გადართეთ კომენტარებში მოცემულ SQLite ბლოკზე. **საბოლოო ჩასაბარებლად აუცილებლად დააბრუნეთ MySQL**, რადგან ეს სავალდებულო მოთხოვნაა.

---

## ნაბიჯი 3 — Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

ეს შექმნის ცხრილებს: `Category`, `Product`, `Order`, `OrderItem` (+ Django-ს built-in auth ცხრილები).

---

## ნაბიჯი 4 — Superuser და სატესტო მონაცემები

```bash
python manage.py createsuperuser
python manage.py seed_data
```

`seed_data` ბრძანება ავტომატურად დაამატებს რამდენიმე კატეგორიასა და პროდუქტს, რომ პროექტი ცარიელი არ იყოს დემოს დროს.

---

## ნაბიჯი 5 — სერვერის გაშვება

```bash
python manage.py runserver
```

გახსენით ბრაუზერში:

- `http://127.0.0.1:8000/` — პროდუქტების სია
- `http://127.0.0.1:8000/admin/` — Django Admin
- `http://127.0.0.1:8000/api/products/` — REST API
- `http://127.0.0.1:8000/register/` — რეგისტრაცია

---

## ნაბიჯი 6 — ფუნქციონალის ხელით შემოწმება (demo-ს წინ გაიარეთ ეს სია)

1. **მთავარი გვერდი** — ნახეთ პროდუქტების სია, გასინჯეთ pagination და კატეგორიით ფილტრაცია.
2. **რეგისტრაცია** → ახალი მომხმარებლის შექმნა `/register/`.
3. **Login/Logout** → `/login/`, `/logout/`.
4. **Access control** — გამოდით სისტემიდან და სცადეთ `/products/create/` გახსნა → უნდა გადაგამისამართოთ login გვერდზე.
5. **CRUD** — შედით სისტემაში და:
   - დაამატეთ ახალი პროდუქტი (`+ ახალი პროდუქტი`),
   - შეცვალეთ იგი (`რედაქტირება`),
   - წაშალეთ ერთ-ერთი სატესტო პროდუქტი.
6. **შეკვეთა** — პროდუქტის გვერდზე დააჭირეთ „შეკვეთა", აირჩიეთ რაოდენობა, შეამოწმეთ `/orders/` გვერდზე.
7. **Admin** — შედით `/admin/`-ში, გახსენით `Products` — შეამოწმეთ `list_display`, `list_filter`, `search_fields`.
8. **REST API** — გახსენით `/api/products/` (DRF-ის browsable UI გამოჩნდება):
   - სცადეთ POST ახალი პროდუქტის API-დან დასამატებლად,
   - სცადეთ უარყოფითი ფასის გაგზავნა → უნდა დააბრუნოს ვალიდაციის შეცდომა,
   - სცადეთ GET/PUT/DELETE კონკრეტულ `/api/products/1/`-ზე.
9. **Password reset** — `/password-reset/` (console backend-ით ემაილის ნაცვლად ტერმინალში დაგიბეჭდავთ ბმულს — იხ. ქვემოთ შენიშვნა).

> **Email-ის შენიშვნა:** დეფოლტად Django ცდილობს რეალურ SMTP სერვერზე გაგზავნას. დემოსთვის დაამატეთ `settings.py`-ში:
> ```python
> EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
> ```
> მაშინ პაროლის აღდგენის ბმული უბრალოდ ტერმინალში დაიბეჭდება.

---

## ნაბიჯი 7 — პროექტის სტრუქტურა

```
shop_project/
├── manage.py
├── requirements.txt
├── README.md
├── shop_project/          # პროექტის კონფიგურაცია
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── shop/                  # მთავარი აპლიკაცია
    ├── models.py          # Category, Product, Order, OrderItem
    ├── views.py           # CRUD + auth + access control
    ├── forms.py
    ├── urls.py
    ├── admin.py
    ├── serializers.py     # DRF
    ├── api_views.py       # DRF ViewSets
    ├── api_urls.py        # DRF router
    ├── management/commands/seed_data.py
    ├── templates/
    │   ├── shop/           (base.html, navbar, product_*, order_*)
    │   └── registration/   (login, register, password_reset_*)
    └── static/shop/css/style.css
```

---

## ნაბიჯი 8 — პრეზენტაციისთვის მომზადება (რჩევები შეფასების გასაუმჯობესებლად)

პროექტი შეფასდება **12-ქულიანი სისტემით**. წარდგენისას:

1. **ახსენით არქიტექტურა** — Model → View → Template ნაკადი, და ცალკე REST API ნაკადი (Model → Serializer → ViewSet).
2. **აჩვენეთ Model-ების კავშირები** — `Product.category` (FK), `Order.products` (M2M through `OrderItem`).
3. **აჩვენეთ, როგორ მუშაობს access control** — სცადეთ წვდომა ავტორიზაციის გარეშე.
4. **აჩვენეთ DRF browsable API** და ახსენით `validate_price`-ის მნიშვნელობა.
5. **მოემზადეთ ახსნათ რატომ გამოიყენეთ** `ManyToManyField(through=...)` და არა უბრალო M2M — რადგან საჭირო იყო დამატებითი ველები (`quantity`, `unit_price`) კავშირზე.
6. თუ გსურთ დამატებითი ქულა (მოთხოვნა #12 ცხრილის ბოლო პუნქტი) — შეგიძლიათ დაამატოთ:
   - საძიებო ველი პროდუქტებზე (`?search=`),
   - API-ზე `filters.SearchFilter` უკვე ჩართულია — `/api/products/?search=laptop`.

---

## ხშირი პრობლემები

| პრობლემა | გადაწყვეტა |
|---|---|
| `django.db.utils.OperationalError` | შეამოწმეთ MySQL გაშვებულია თუ არა და `DB_*` environment variables სწორია |
| `mysqlclient` არ ყენდება | იხ. ნაბიჯი 1-ის შენიშვნა (pymysql alternative) |
| Static ფაილები არ ჩანს | გაუშვით `python manage.py collectstatic` production-ისთვის; dev-ში `DEBUG=True` საკმარისია |
| 403 CSRF შეცდომა | დარწმუნდით, ყველა ფორმაში არის `{% csrf_token %}` (უკვე დამატებულია ყველგან) |

წარმატებები პროექტის ჩაბარებაში! 🎓
