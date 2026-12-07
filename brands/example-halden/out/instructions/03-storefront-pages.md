# Halden: Storefront Pages

> Part of the Halden design instructions. Every page in scope and the components it must contain.
> Start with [00-start-here.md](00-start-here.md). Generated from `brand.json`; change the brief and rebuild instead of editing this file.

Reference build: `storefront.html` (open it and use the left sidebar to move between pages). Screenshots, if generated, are in `screenshots/`.

## 1. Global frame

- Header on `surface`; the category bar is dark (`foreground` fill, light text).
- Top bar: country, language and currency on the left, account on the right.
- Category navigation: Tents, Sleeping, Backpacks, Clothing, Camp kitchen. Each opens a mega menu with its sub-categories and one promotion.
- Footer: link columns, contact, newsletter. Checkout and sign-in drop the header and footer for a minimal frame.

## 2. Pages

### Home

Must contain: Top bar (country, language, currency); Header with logo, search, account actions; Category navigation; Shopping assistant entry; Hero banner; Product card; Category card; Promo card; Article card; Footer.

### Category listing

Must contain: Breadcrumb; Category tree; Filter group; Price range; Sort bar and view toggle; Product card; Pagination; Footer.

### Product detail

Must contain: Breadcrumb; Gallery; Gallery thumbnails; Price block; Volume pricing table; Quantity selector; Add to cart; Delivery estimate; Bundle; Tabs; Related products.

### Cart

Must contain: Cart line with quantity; Order summary; Promo code; Alert; Checkout button.

### Checkout

Must contain: Step indicator; Form field; Delivery options; Order summary; Minimal header.

### Order confirmation

Must contain: Confirmation hero; Order tracker; Order items and totals; Recommendations.

### Account

Must contain: Account navigation; Latest order; Order list; Status badge; Stat tiles.

### Sign in and register

Must contain: Form field; Primary button; Card.

### Search

Must contain: Search field; Search button.

### Shopping assistant

Must contain: Topic shortcuts; Chat input; Starter prompts.

## 3. Rules for every page

- One primary action per view. On a product page it is “Add to cart”; in the cart it is “Go to checkout”.
- Show price, availability and delivery estimate before the customer has to ask.
- Empty, loading and error states are part of the page: an empty cart, no search results and a failed payment each need a message and a next step.
- Mobile is designed, not derived: filters move to a drawer, the gallery becomes swipeable, the add-to-cart bar stays reachable.
