# Ready eCommerce — QA testing, bug fixing and test automation

**Arifur Rahman Tuhin** · Software QA Engineer · [@tuhin-swe](https://github.com/tuhin-swe) · arifur.swe@gmail.com\
**Project:** Ready eCommerce, a multi-vendor marketplace with six businesses on one platform: Mall (shops), Food (restaurants), Fresh (groceries), Service (home services), Send (parcels) and Fast (quick delivery). A Laravel 13 backend with the admin panel and the seller web panel, a Vue customer website, and three Flutter apps for customers, sellers and riders.\
**Period:** 15 Sep – 12 Dec 2026 (fixes and test automation from 29 Nov)

I tested the whole platform as every kind of user, wrote each issue up in a bug report, and then fixed the issues myself on separate QA branches in all four code repositories. I checked every fix in a real browser, or on an Android emulator for the apps, before marking it fixed. I also wrote automated tests for the fixes and the new features: **303 backend tests** and **110 Flutter tests**. The full suites pass: **2,011 backend tests** and **2,860 app tests**.

> The bug report itself is a private Google Sheet. It has a `Summary` tab, one tab per part (`Admin Panel` ADM-xx, `Website` WEB-xx, `Customer App` CUST-xx, `Seller App` SELL-xx, `Rider App` RIDER-xx) and a finishing list of the client's change requests. The IDs below point to its rows. This page shows my work; no company or client data, code or credentials are included. The screenshots use demo data from a local copy, with names, phone numbers and logos replaced.

---

## In numbers

| | |
|---|---|
| Items in the bug report | **137**: Admin Panel 35, Website 17, Customer App 22, Seller App 41, Rider App 22 |
| Severity | Critical 11 · Major 73 · Medium 8 · Minor 28 · Low 12 (5 not set) |
| Priority | High 72 · Medium 42 · Low 13 (10 not set) |
| Status | **114 fixed** · 1 in progress (Google sign-in in the customer app waits for a setting on the live server) · 1 open (a content item) · 21 newer rows without a status yet |
| Client change requests | **80** in the finishing list (2–12 Dec), **all done** |
| Code changes | **130 commits** in 4 repositories, 1,484 files: backend, admin and website 60 · seller app 25 · customer app 40 · rider app 5 |
| Tests I wrote | **303 backend tests** (PHPUnit, 67 files) · **110 Flutter tests** (23 files) |
| Full test suites | Backend: **2,011 passed**, 9 skipped · Apps: **2,860 passed** (seller 1,174 · customer 1,271 · rider 415) |
| Languages | English, Bangla and Arabic in the panels, the website and all three apps (7,859 Bangla texts in the panels and website) |
| Speed | Home API: **1,369 → ~180** database queries per call · one product list page: **1,885 → ~32** |

90 of the 137 IDs are named in my commits. Most of the others were client requests done in the 8–10 Dec rounds, whose commits are named by date.

## How I worked

1. **Test** each part as every kind of user: guest, customer, each type of seller (Mall shop, restaurant, grocery, home-service provider), shop staff, admin, and the rider app.
2. **Report** each issue in the sheet with steps, the exact test data, expected and actual result, severity and priority.
3. **Fix** it on a QA branch in each repository, never on the main or live branch. A commit names its bug IDs, for example `fix(order): release stock on cancel and record the cancel reason (SELL-06, SELL-15)`.
4. **Verify** it in headless Chrome at desktop and phone width (390 px), in light and dark mode, and in English, Bangla and Arabic. App changes I also checked on an Android emulator.
5. **Automate** it: a backend test for server changes and a Flutter test for app logic and screens, so a later change that breaks it is caught at once.
6. **Update** the bug row, and log each client request in the finishing list with its commit.

---

## Automated testing

The test code stays with the project, so it is not published here; this section shows what it covers and the results.

![Backend test run](screenshots/test-01-backend-tests.jpg)

### Backend tests (PHPUnit) — 303 tests I wrote, all passing

| Area | Tests | What is covered |
|---|---:|---|
| Seller panel and app features | 59 | Restaurants run food orders and the menu from the web panel; service providers run bookings and services. Review replies, holiday mode, orders that move one step at a time, the business advisor, product coins, shipping labels, Fresh weight, the seller university and the income page match the app. |
| Campaigns, discovery and the AI assistant | 46 | Every campaign rule, Similar / Trending / Recommended lists, search suggestions, Featured For You, the AI assistant's comparisons and picks, and AI features that fail gracefully. |
| Access control and roles | 35 | Sellers open only their own records, shop staff get only the pages they were given, a role cannot be deleted while people have it, an admin's password change needs the owner's approval. |
| Purchases, suppliers and stock | 31 | One-page purchase, paid and due per invoice, supplier balance after returns, numbers that never repeat, the stock report and each product's history. |
| Money | 30 | No earnings on cancelled or rejected orders, commission counted once, refunds, stock released on cancel, re-order amounts, the Business Overview and seller performance figures. |
| Languages, admin pages and alerts | 28 | The apps' Bangla reaches the server, admin pages that crashed, bell alerts (help messages, pre-orders, new sellers), settings saved safely, SEO and speed, mail kept local on a test copy. |
| Onboarding and shop settings | 17 | Website seller sign-up with KYC documents, shop edit, the online / offline switch, shop settings that did nothing. |
| Delivery and addresses | 14 | Weight-based delivery charge, the default address, address lines, delivery time units, courier area names, parcel payment gateways. |
| Payments and accounts | 13 | Gateway choice (bKash, Nagad, SSLCommerz, EPS), Facebook login, account delete, profile update. |
| Fresh (sell by weight) | 11 | Price and stock per kg / g / l / ml, prep options, the weighed bill. |
| Food | 11 | Up to three cuisines, dishes sold only in their hours, kitchen tickets (KOT), the restaurant's business report. |
| Home service | 8 | Extra parts and charges the customer approves, the provider's business report, upload limits. |

### App tests (Flutter) — 110 tests I wrote, all passing

| App | Tests | What is covered |
|---|---:|---|
| Seller app | 61 | Order updates and status texts, home-service extras and the business report, overdue bookings, Fresh weight, the restaurant round, the performance screen, closed registration, dates and counts. |
| Customer app | 48 | Fresh weight and the weighed bill, approving extra service charges, Facebook login, the food basket and ratings, product filters, the cart reloading, the AI assistant, labels and addresses. |
| Rider app | 1 | The 5-second check for new delivery offers comes back after the app was paused. |

Several screen tests draw a screen 390 px wide, in Bangla and with large text, and fail on any overflow.

![App test runs](screenshots/test-02-app-tests.jpg)

### Speed: the busiest API calls

A QA item asked how many users the platform can take at once. Measuring the busiest calls showed the database doing far too much work per request, so I fixed that first (same data, warm cache):

| Request | Database queries before | After |
|---|---:|---:|
| Home (`/api/home`) | 1,369 | ~180 |
| Categories | 773 | 3 |
| One page of a product list | 1,885 | ~32 |

Each product card loaded its reviews, orders, sizes, colours, shop and campaigns one by one; a list now loads them once for the whole page. I also added the missing database indexes, and wrote a capacity guide for the live server with a k6 shopper script to measure the real number there.

---

## New features I built

| Feature | IDs / date | What it does |
|---|---|---|
| **The seller web panel does what the app does** | SELL-11, requests of 09 Dec | Restaurants and home-service providers run their business from the web panel too: food orders with kitchen tickets (KOT) and steps, the menu, bookings and services, account health, business advisor, shipping labels, reviews, the seller university, weight adjustment, coin orders and the service report. |
| **Fresh: sell by weight** | requests of 08 Dec | Price and stock per kg, g, l or ml; cleaning and cutting options with their charge; a weighed bill the customer approves before the order goes on. |
| **Home service: extra parts and charges** | requests of 08 Dec | The provider adds parts or extra work during a job and the customer approves or rejects each one in the app. Approved amounts join the bill, and the commission and cash follow. A business report (daily, monthly, yearly or custom) with PDF and Excel. Overdue bookings expire by themselves. |
| **Seller performance and account health** | requests of 08 Dec | Success, cancellation, on-time and rating figures, and a performance score. Orders the customer cancels do not lower it. |
| **Admin Business Overview** | requests of 08 Dec | What is running right now in each business, a report for any period, and the net profit after expenses and payment gateway fees. |
| **Delivery & Courier on one page** | requests of 09 Dec | Charges inside and outside the city, free delivery over an amount, a weight table, a price checker and the courier links. Checkout and orders use the same rule. |
| **Easy purchases and stock** | ADM-02, ADM-07, ADM-10, ADM-22 … ADM-32 | A one-page New Purchase with paid and due per invoice, returns, supplier balances, buying by colour and size, and a stock report with each product's history. |
| **Campaigns, discovery and an AI assistant** | 01 Dec | Every campaign rule the client asked for. Similar, Trending and Recommended lists, and search suggestions that follow the category. An AI shopping assistant across every service, with product comparisons and order tracking. |
| **Payments and sign-in** | 01 Dec, requests of 08 Dec | bKash, Nagad and SSLCommerz beside EPS, each switched on by the admin. Facebook login on the apps and the website. |
| **Restaurants and shops** | SELL-19, 03 Dec | A restaurant can serve up to three cuisines. A shop can switch itself online or offline. |
| **Shop staff with permissions** | 12 Dec | A shop's staff roles can get any seller page; restaurants and service shops see only their own pages. |
| **Bangla and Arabic everywhere** | WEB-10, 03 Dec | The panels, the website and the apps in English, Bangla and Arabic. The apps follow the languages the admin turns on. |

| Seller web panel: a restaurant's dashboard | Food orders with their steps |
|---|---|
| ![Restaurant dashboard](screenshots/shop-01-food-dashboard.jpg) | ![Food orders](screenshots/shop-02-food-orders.jpg) |
| **A food order** | **The menu, by section** |
| ![Food order](screenshots/shop-03-food-order.jpg) | ![Menu](screenshots/shop-04-food-menu.jpg) |
| **Fresh: sell by weight, cleaning and cutting options** | **Home service: a booking that waits for the provider** |
| ![Sell by weight](screenshots/shop-14-fresh-sell-by-weight.jpg) | ![Booking](screenshots/shop-11-service-booking.jpg) |
| **Seller performance and account health** | **Business advisor** |
| ![Account health](screenshots/shop-16-account-health.jpg) | ![Business advisor](screenshots/shop-17-business-advisor.jpg) |
| **Admin: Business Overview** | **Admin: Delivery & Courier with a price checker** |
| ![Business Overview](screenshots/admin-02-business-overview.jpg) | ![Delivery and courier](screenshots/admin-03-delivery-courier.jpg) |
| **New purchase on one page** | **Stock report** |
| ![New purchase](screenshots/shop-18-new-purchase.jpg) | ![Stock report](screenshots/shop-19-stock-report.jpg) |

## The last round (10–12 Dec): A to Z check, user manual, staff and security

**A to Z check (10 Dec).** I went through every business end to end once more and fixed what I found. A shop that delivers by itself and takes the cash now owes only the commission and fees, and keeps its own tip; older food orders missing the commission were corrected. The rider tip shows on the food order, the admin page, the invoice and the API, so the rows add up to what the customer pays. A weighed bill makes the order wait for the customer's answer. Overdue home-service bookings expire. "Order again" uses the shop's own prefix, price sorting uses the price the customer sees, and a delivery time keeps its unit (30 min, 2–3 days).

**The user manual (10 Dec).** While writing the user manual I found 8 more problems and fixed them. A role could be deleted while people had it. Some admin screens could not be given to a role. Mall orders, service bookings and parcels had no "mark as refunded". Customers could not really delete their account. The website's food order lacked the delivery code, the rider tip and the photo. Three shop settings did nothing, and Bangla texts with an apostrophe were not translated.

**Shop staff and security (12 Dec).** A shop's staff roles can now be given every seller page, and the last security gaps I found were closed (the details are left out on purpose).

| Shop staff: the owner ticks what each role may do | Admin: roles |
|---|---|
| ![Staff permissions](screenshots/shop-06-staff-permissions.jpg) | ![Roles](screenshots/admin-05-roles.jpg) |
| **Admin: what each role may do** | **Admin: shop settings that now work** |
| ![Role permissions](screenshots/admin-06-role-permissions.jpg) | ![Shop settings](screenshots/admin-04-shop-settings.jpg) |
| **Admin: food reports** | **Admin: service reports** |
| ![Food reports](screenshots/admin-07-food-reports.jpg) | ![Service reports](screenshots/admin-08-service-reports.jpg) |

## How I made the user experience better

- **Say why.** The cart says why the delivery charge is what it is and when delivery is free, and shows the regular total next to the discount. No delivery charge is guessed before there is an address.
- **The customer approves every change in money.** A weighed bill and a provider's extra parts wait for the customer's yes.
- **Clear states.** Bookings show "Waiting for the provider" and "Overdue", a seller who cancels is asked why, and order codes and the cash due on delivery are the same everywhere.
- **Less typing.** Searchable country, city, zone and area pickers; a tap on the map fills the address; sellers type their own SKU or generate one.
- **Works on a phone, in the dark and in three languages.** I checked pages at 390 px, in dark mode and in Bangla and Arabic: badges are no longer cut, the rider's slide button shows its whole text in Bangla, and the food screens follow dark mode.
- **Nothing crashes on a "no".** Re-order, the AI features and old admin links show a message instead of an error page.

---

## Highlights

### Security issues found and fixed

I found and fixed **11 security issues**: sellers able to open other sellers' records, invoices and exports open without signing in, shop staff able to act on users outside their shop, a rider's location visible to others, and actions that skipped their permission check. The exact pages are left out here on purpose.

### Bangla and Arabic

| Admin dashboard in Bangla | Admin dashboard in Arabic |
|---|---|
| ![Bangla](screenshots/admin-09-dashboard-bangla.jpg) | ![Arabic](screenshots/admin-10-dashboard-arabic.jpg) |
| **Restaurant dashboard in Bangla** | **Website product page in Arabic** |
| ![Seller Bangla](screenshots/shop-09-food-dashboard-bangla.jpg) | ![Website Arabic](screenshots/web-11-product-arabic.jpg) |
| **Website product page in Bangla** | **Website Food page in Bangla** |
| ![Product Bangla](screenshots/web-10-product-bangla.jpg) | ![Food Bangla](screenshots/web-09-food-bangla.jpg) |

### Dark mode and phones

| Admin dashboard (dark) | Seller dashboard (dark) |
|---|---|
| ![Admin dark](screenshots/admin-11-dashboard-dark.jpg) | ![Seller dark](screenshots/shop-20-mall-dashboard-dark.jpg) |
| **Website Food page (dark)** | **Website product page (dark)** |
| ![Food dark](screenshots/web-05-food-dark.jpg) | ![Product dark](screenshots/web-06-product-dark.jpg) |

| Restaurant dashboard | Food orders | Website Food page | Product page |
|---|---|---|---|
| ![Seller phone](screenshots/shop-07-food-dashboard-phone.jpg) | ![Orders phone](screenshots/shop-08-food-orders-phone.jpg) | ![Food phone](screenshots/web-07-food-phone.jpg) | ![Product phone](screenshots/web-08-product-phone.jpg) |

### The customer website

| Product page | Food |
|---|---|
| ![Product](screenshots/web-01-product.jpg) | ![Food](screenshots/web-02-food.jpg) |
| **Home services** | **Fresh (groceries) in its own green theme** |
| ![Service](screenshots/web-03-service.jpg) | ![Fresh](screenshots/web-04-fresh.jpg) |
| **My account** | **Order history** |
| ![Dashboard](screenshots/web-12-dashboard.jpg) | ![Order history](screenshots/web-13-order-history.jpg) |
| **My food orders** | **A food order: delivery code, rider tip and steps** |
| ![Food orders](screenshots/web-14-food-orders.jpg) | ![Food order](screenshots/web-15-food-order.jpg) |
| **Send: book a parcel** | **Help & Support** |
| ![Send](screenshots/web-16-send.jpg) | ![Support](screenshots/web-17-support.jpg) |

### More seller and admin pages

| Admin dashboard | Mall shop dashboard |
|---|---|
| ![Admin dashboard](screenshots/admin-01-dashboard.jpg) | ![Mall dashboard](screenshots/shop-15-mall-dashboard.jpg) |
| **Restaurant: sales report** | **Home service: business report** |
| ![Food sales report](screenshots/shop-05-food-sales-report.jpg) | ![Service report](screenshots/shop-12-service-business-report.jpg) |
| **Home service: bookings** | **Fresh: products** |
| ![Bookings](screenshots/shop-10-service-bookings.jpg) | ![Fresh products](screenshots/shop-13-fresh-products.jpg) |

---

## Tools

Laravel 13 / PHP 8.4 / MySQL · Blade and Bootstrap (admin and seller panels) · Vue 3, Pinia and Tailwind (website) · Flutter with Riverpod (three apps) · **PHPUnit** · **flutter_test** · **k6** (load-test script) · Playwright and headless Chrome for page checks and screenshots · Android emulator · Google Sheets for the bug report · Git.

The test data in the screenshots (shops, customers, orders) is demo data from a local copy of the project.

---

## Every change, in order

Each commit on my QA branches (all authored by Arifur Rahman Tuhin, [@tuhin-swe](https://github.com/tuhin-swe)), oldest first. An ID links a change to its row in the bug report; "client requirements of 08-Dec" and the like point to the client's finishing list. Security fixes are described without details.

### Backend, admin panel and website (60)

| # | Date | Commit | Change |
|---|---|---|---|
| 1 | 2026-11-29 | `f5af21d1` | fix: change quantity or remove items from Your Order on checkout (WEB-03) |
| 2 | 2026-11-29 | `b7012813` | feat: sticky Place Order bar on mobile checkout |
| 3 | 2026-11-29 | `c8a6d694` | feat: items per page option on product listings (WEB-05) |
| 4 | 2026-11-29 | `2414d6b8` | fix: keep category sub-menu below the sticky header on scroll (WEB-06) |
| 5 | 2026-11-29 | `8a02f0ff` | fix: QA round fixes for website, admin, seller panel and purchase |
| 6 | 2026-11-30 | `ac3443aa` | fix: admin panel issues ADM-12 to ADM-18 |
| 7 | 2026-11-30 | `922e085b` | fix(product): accept alphanumeric seller SKU (SELL-01) |
| 8 | 2026-12-01 | `fe4802ca` | feat(food): restaurants can serve up to three cuisines |
| 9 | 2026-12-01 | `5081b031` | fix(seller): seller panel permissions; security fix (access control) (SELL-03, SELL-04, SELL-05) |
| 10 | 2026-12-01 | `aeebec6d` | fix(order): release stock on cancel and record the cancel reason (SELL-06, SELL-15) |
| 11 | 2026-12-01 | `e698c2a0` | fix(shop): shop edit saves correctly (SELL-07) |
| 12 | 2026-12-01 | `cb319d63` | fix(delivery): weight based delivery charge (SELL-08) |
| 13 | 2026-12-01 | `f6a43f97` | feat(seller): KYC documents in website seller registration (SELL-10) |
| 14 | 2026-12-01 | `8dbb330b` | feat(seller): food menu and services in the seller web panel (SELL-11) |
| 15 | 2026-12-01 | `04fbafa2` | fix(upload): photos and documents up to 10 MB (SELL-12) |
| 16 | 2026-12-01 | `28585dcd` | fix(ai): seller AI insights, chat and SEO handle failures (SELL-13, SELL-14) |
| 17 | 2026-12-01 | `97abc332` | fix(ui): dark mode fixes and panel styles |
| 18 | 2026-12-01 | `fab7c0a1` | chore(lang): Arabic and Bangla strings for the new seller pages |
| 19 | 2026-12-01 | `272f4e96` | fix(seller-api): dashboard sales chart counts the right months (SELL-16) |
| 20 | 2026-12-01 | `06826a94` | fix(seller-panel): dashboard order cards open the seller's own orders |
| 21 | 2026-12-01 | `9ab1e7a7` | fix(earnings): no earnings on rejected or cancelled orders, commission counted once |
| 22 | 2026-12-01 | `bd419952` | feat(seller-web): Food and Home Service sellers run their business from the web panel |
| 23 | 2026-12-01 | `28f7bd69` | chore(seed): QA demo seller for every business type with 12 items each |
| 24 | 2026-12-01 | `453ab1f2` | fix(cart): add-to-cart adds the picked quantity to an existing line (CUST-03) |
| 25 | 2026-12-01 | `f1d1af4d` | feat(cart): checkout summary explains the delivery charge (CUST-05) |
| 26 | 2026-12-01 | `ee890d9c` | fix(ai-support): policy questions get the store's own policy page (CUST-15) |
| 27 | 2026-12-01 | `c598a4ec` | feat(parcel): Send is priced per road km, not straight-line km (CUST-11) |
| 28 | 2026-12-01 | `cb431a26` | fix(address): city / zone / area names trimmed and sorted A-Z (CUST-02) |
| 29 | 2026-12-01 | `ddd629e0` | feat(cart): no guessed delivery charge without an address |
| 30 | 2026-12-01 | `a8fe866c` | fix(address): a customer's first address becomes their default |
| 31 | 2026-12-01 | `aaac3eaa` | feat(cart): summary shows the regular total and the product discount |
| 32 | 2026-12-01 | `ff894665` | feat(cart): say when delivery is free |
| 33 | 2026-12-01 | `e705cf2f` | feat(payment): bKash, Nagad and SSLCommerz back beside EPS, each switched by the admin |
| 34 | 2026-12-01 | `a90babb1` | feat(campaign): every campaign rule the client asked for, and all running campaigns on home |
| 35 | 2026-12-01 | `93911e28` | feat(discovery): Similar and Trending on product pages, recommendations that follow the search |
| 36 | 2026-12-01 | `2b8f37ee` | feat(ai-assistant): every service, product comparison cards, tracking and personal picks |
| 37 | 2026-12-01 | `f2608d4b` | perf(api): product lists load in a few queries; capacity guide and load test |
| 38 | 2026-12-01 | `e1405374` | chore(lang): Bangla and Arabic strings for campaigns, discovery and the AI assistant |
| 39 | 2026-12-01 | `1add4375` | fix(ai-assistant): comparisons for products in different categories and over the budget |
| 40 | 2026-12-01 | `ac664511` | fix(discovery): search suggestions follow the category most hits share |
| 41 | 2026-12-01 | `14831546` | feat(seller-dashboard): sales chart by hour, day or month |
| 42 | 2026-12-02 | `319583b0` | fix(admin): pages that crashed on a link or an old URL |
| 43 | 2026-12-02 | `0487f169` | fix(orders): order codes, cash due on delivery, re-order checks |
| 44 | 2026-12-02 | `6f6bbbb7` | fix: security fix (access control) |
| 45 | 2026-12-02 | `7efc7b02` | chore(qa): a QA customer account in the QA seller seeder |
| 46 | 2026-12-02 | `946ee70f` | fix(rider): offer drop name falls back to customer name when address has none (RIDER-22) |
| 47 | 2026-12-02 | `d2023d00` | fix(seller-wallet): count Food and Service sales; correct period filters |
| 48 | 2026-12-02 | `9e80a6d0` | feat(web): Fresh pages wear the app's green theme |
| 49 | 2026-12-02 | `f9fe2113` | fix(web): maps use the key from Admin > Google Maps configuration |
| 50 | 2026-12-02 | `83171de8` | feat(address): a tap on the map fills the address form |
| 51 | 2026-12-02 | `93e3888b` | fix(shops): an open shop no longer shows Offline |
| 52 | 2026-12-03 | `74b547bc` | feat(shops): seller Online / Offline switch; fix seller login crash |
| 53 | 2026-12-03 | `721961e5` | feat(admin): tidier Edit Shop page |
| 54 | 2026-12-03 | `29b4e511` | feat(security): an extra check before an admin's password is changed |
| 55 | 2026-12-03 | `ba936dcf` | fix(api): the apps' Bangla (bn) reaches the server |
| 56 | 2026-12-08 | `c703f380` | feat: client requirements of 08-Dec (server, admin and website) |
| 57 | 2026-12-09 | `9de44025` | feat: client requirements of 09-Dec (server, admin and website) |
| 58 | 2026-12-10 | `b00bb2b2` | fix: A to Z check of 10-Dec (server, admin and website) |
| 59 | 2026-12-10 | `61f27f9e` | fix: the 8 problems found while writing the user manual (server, admin and website) |
| 60 | 2026-12-12 | `dd30727a` | fix: shop staff permissions and closed security gaps (server, admin and website) |

### Seller app (25)

| # | Date | Commit | Change |
|---|---|---|---|
| 1 | 2026-11-30 | `cace9da` | chore(ios): raise deployment target to 15.0 for firebase_auth |
| 2 | 2026-11-30 | `486757c` | chore: point the app at a local backend for QA |
| 3 | 2026-11-30 | `980e65e` | fix(product): let sellers type their own SKU; fix 'Generate Code' typo (SELL-01, SELL-09) |
| 4 | 2026-11-30 | `b3f48f7` | fix(kyc): keep a seller under review on the KYC screen (SELL-10) |
| 5 | 2026-11-30 | `343be4c` | fix(upload): raise image/document upload limit to 10 MB (SELL-12) |
| 6 | 2026-11-30 | `8f21ffd` | feat(order): ask the seller why when cancelling an order (SELL-15) |
| 7 | 2026-12-01 | `fae7b52` | fix(food-dashboard): stop the KPI tiles overflowing |
| 8 | 2026-12-01 | `7ea56ad` | fix(dashboard): sales chart shows all 12 months on a real scale (SELL-16) |
| 9 | 2026-12-01 | `35045fd` | fix(profile): drop the Categories count from the seller profile (SELL-05) |
| 10 | 2026-12-01 | `ab7561c` | feat(food): a restaurant can serve up to 3 cuisines (SELL-19) |
| 11 | 2026-12-01 | `19a08b9` | fix(food-dashboard): chart axes and the all-time order count |
| 12 | 2026-12-01 | `99d8604` | fix(nav): readable count badge on the Bookings / Orders tab |
| 13 | 2026-12-01 | `b4d5d34` | feat(wallet): clearer My Income screen with payout methods up front |
| 14 | 2026-12-01 | `ce1fb14` | feat(dashboard): sales statistics by day and month, with the period total |
| 15 | 2026-12-02 | `fcdf9e1` | feat(campaign): every campaign rule in the seller app; fresh invoice links |
| 16 | 2026-12-02 | `bb59cb5` | chore(config): point the app at the live server |
| 17 | 2026-12-02 | `36d515c` | feat(product): friendlier long description on Add / Edit Product |
| 18 | 2026-12-03 | `2afcb3a` | chore(config): pick the server at build time |
| 19 | 2026-12-03 | `2784bad` | feat(profile): Online / Offline switch for the shop |
| 20 | 2026-12-03 | `48ec29f` | feat(registration): clearer seller type screen |
| 21 | 2026-12-03 | `9bf8c3b` | feat(l10n): full Bangla and Arabic; languages follow the admin |
| 22 | 2026-12-08 | `9152489` | feat: client requirements of 08-Dec (seller app) |
| 23 | 2026-12-09 | `44ae4df` | feat: client requirements of 09-Dec (seller app) |
| 24 | 2026-12-10 | `df768ef` | fix: A to Z check of 10-Dec (seller app) |
| 25 | 2026-12-10 | `6084de6` | fix: closed seller registration is shown before the form |

### Customer app (40)

| # | Date | Commit | Change |
|---|---|---|---|
| 1 | 2026-12-01 | `e5168f72` | CUST-01: searchable country picker on sign-up |
| 2 | 2026-12-01 | `c538046a` | CUST-02: searchable City / Zone / Area on Add New Address |
| 3 | 2026-12-01 | `5f677835` | CUST-04: cart +/- changes only the row that was tapped |
| 4 | 2026-12-01 | `ad1f270f` | CUST-03: quantity picker on Product Details |
| 5 | 2026-12-01 | `e5052304` | CUST-06: cart keeps the customer's shop ticks when a quantity changes |
| 6 | 2026-12-01 | `1930f412` | CUST-05: show why the delivery charge is what it is |
| 7 | 2026-12-01 | `7215afea` | CUST-07: cart is priced for the default address, so Checkout does not change it |
| 8 | 2026-12-01 | `326e64e4` | CUST-08: Call and Message the assigned rider from Order Details |
| 9 | 2026-12-01 | `76a1030c` | CUST-13: product card rating readable in dark mode |
| 10 | 2026-12-01 | `fa030ee1` | CUST-12: Food screens follow Dark Mode |
| 11 | 2026-12-01 | `04eb2649` | CUST-14: restaurant page shows its rating and opening hours |
| 12 | 2026-12-01 | `4a09ec96` | CUST-09, CUST-10: product grid spacing (uniform grid kept) |
| 13 | 2026-12-01 | `f2af368f` | CUST-11: live tracking shows the distance along the roads |
| 14 | 2026-12-01 | `efacca75` | Product details: Quantity under Colour / Size, in a matching card |
| 15 | 2026-12-01 | `1085cab5` | Product details: exact stock of the picked colour / size |
| 16 | 2026-12-01 | `7e1a5988` | Cart / Checkout: delivery charge only once there is an address |
| 17 | 2026-12-01 | `8979140b` | Cart / Checkout: the product discount shows as Discount |
| 18 | 2026-12-01 | `8cd3891a` | Cart / Checkout: a free delivery shows as 'Free', with the reason |
| 19 | 2026-12-01 | `5965453b` | CUST-08: Order Details says where the rider's Call / Message will be |
| 20 | 2026-12-01 | `be0ef3e8` | Product grid: each product in its own card |
| 21 | 2026-12-01 | `47a93e82` | Home banner: page dots fit with many banners |
| 22 | 2026-12-01 | `c98cf366` | Product grid: smaller gap between rows (18 -> 8) |
| 23 | 2026-12-01 | `5ab8e200` | CUST-10: product grid in staggered 'vertical up-down' columns |
| 24 | 2026-12-01 | `cf71bef4` | Google Maps key with billing for road routes (CUST-11) |
| 25 | 2026-12-01 | `e12ff15f` | Categories tab: shop by sub-category |
| 26 | 2026-12-01 | `76ad2960` | Product details: Trending Products under Similar Products |
| 27 | 2026-12-01 | `78d2087e` | AI assistant across every service in the app |
| 28 | 2026-12-01 | `0de7a1e5` | Home: every running campaign, not only one |
| 29 | 2026-12-01 | `01f20d80` | fix(products): each list keeps its own products; Recommended for you under results |
| 30 | 2026-12-02 | `a42c89e7` | Food dish page: Trending row |
| 31 | 2026-12-02 | `e7a24dac` | Service page: Trending row |
| 32 | 2026-12-02 | `2eabecbf` | Re-order: no crash when the server says no |
| 33 | 2026-12-02 | `6d6991c1` | Order details: invoice / receipt from a fresh signed link |
| 34 | 2026-12-02 | `b7f079a5` | feat(fresh): product reviews show 3 first, View More shows the rest |
| 35 | 2026-12-03 | `13f13c36` | chore(config): pick the server at build time |
| 36 | 2026-12-03 | `3e5c0616` | feat(l10n): full Bangla and Arabic; languages follow the admin |
| 37 | 2026-12-08 | `16267831` | feat: client requirements of 08-Dec (customer app) |
| 38 | 2026-12-09 | `72fb9342` | feat: client requirements of 09-Dec (customer app) |
| 39 | 2026-12-10 | `d83ac78a` | fix: A to Z check of 10-Dec (customer app) |
| 40 | 2026-12-10 | `4233c88f` | fix: deleting the account really deletes it |

### Rider app (5)

| # | Date | Commit | Change |
|---|---|---|---|
| 1 | 2026-12-02 | `7e31fff` | fix: QA fixes from Rider App sheet (RIDER-04..RIDER-22) |
| 2 | 2026-12-03 | `8864fd4` | chore(config): pick the server at build time |
| 3 | 2026-12-03 | `4d108ab` | feat(l10n): full Bangla and Arabic; languages follow the admin |
| 4 | 2026-12-10 | `bf1ddb1` | fix: A to Z check of 10-Dec (rider app) |
| 5 | 2026-12-10 | `a5e20cc` | fix: the slide button shows its whole text in Bangla |

