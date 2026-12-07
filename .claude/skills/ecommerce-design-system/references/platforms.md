# Platform notes: what the technology answer changes

The platform decides two things: **the format the design system is delivered in**, and **how much of the mocked checkout and page layout can be built as drawn**. Platform capabilities change between versions and plans, so before you record a constraint in `technology.constraints`, check the vendor's current documentation with a web search and cite the page in `provenance`. The table below tells you what to look up; it is a checklist, not a statement of current fact.

| Platform | Typical frontend routes | Look up and record |
|---|---|---|
| Shopify | Liquid theme with sections; headless storefront through the Storefront API | How far checkout can be changed on the client's plan (branding settings, extensions); whether B2B features are on their plan; theme settings as the home for tokens |
| Shopware 6 | Twig storefront theme; CMS layouts for content pages; headless through the Store API | Which pages are CMS layouts and which are fixed templates; theme configuration fields for tokens; B2B components licence |
| Adobe Commerce / Magento | Luma or Hyvä theme; headless or PWA | Which theme base is used (it changes the CSS approach entirely); checkout module in use; B2B module |
| commercetools | API only: the frontend is always custom | Nothing limits layout; record which frontend framework and CMS provide the pages |
| Salesforce Commerce Cloud | SFRA templates; Composable Storefront (PWA Kit) | Which of the two; Page Designer components for content |
| BigCommerce | Stencil theme; headless | Checkout customisation route; multi-storefront and B2B edition |
| WooCommerce | WordPress theme, block-based or classic | Block checkout or classic; which page builder, if any |
| SAP Commerce | Composable Storefront (Angular) | Version; CMS component model |

## How the answer changes the output

- **Headless on Next.js or React**: deliver `tokens.shadcn.css` and use the CommerceBooster UI kit directly. The mocked pages are the build target.
- **Platform theme**: deliver `tokens.json` and map it to the theme's settings; the kit is a visual reference, not the code. Say so in the summary.
- **Restricted checkout**: keep the mocked checkout, but record in `technology.constraints` which parts are platform-controlled, so nobody promises the client a layout the platform will not allow.
- **Not decided**: build for headless and list the decision as an open question.
