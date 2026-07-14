# MIT558 - E-Commerce - Elective Notes

## Course Overview

**Credits:** 3  
**Course Type:** Elective

This course covers electronic commerce concepts including business models, online payment systems, security, digital marketing, and e-commerce platform development.

---

## Unit 1: Introduction to E-Commerce

**Definition:** E-commerce is the buying and selling of goods and services using the internet and other digital networks.

**E-Commerce Types:**

| Type | Description | Example |
|------|-------------|---------|
| **B2C** | Business to Consumer | Amazon, Walmart |
| **B2B** | Business to Business | Alibaba, Grainger |
| **C2C** | Consumer to Consumer | eBay, Craigslist |
| **C2B** | Consumer to Business | Freelancer, Upwork |
| **G2C** | Government to Citizen | Tax filing, licenses |
| **M-Commerce** | Mobile commerce | Apps, mobile payment |

**E-Commerce Business Models:**
- **E-tailer:** Online retail store
- **Marketplace:** Platform connecting buyers/sellers (Amazon, eBay)
- **Subscription:** Recurring revenue (Netflix, Spotify)
- **Freemium:** Free basic + paid premium (Dropbox, LinkedIn)
- **Affiliate:** Commission-based referrals
- **Dropshipping:** No inventory held by seller
- **Digital Products:** Software, courses, media

## Unit 2: E-Commerce Infrastructure

**Hardware:**
- Web servers, application servers, database servers
- Load balancers, CDN, firewalls

**Software:**
- E-commerce platforms: Shopify, Magento, WooCommerce, BigCommerce
- Payment gateways: Stripe, PayPal, Square
- Shopping cart systems

**Network:**
- Internet connectivity, bandwidth
- SSL/TLS for secure transactions
- API integration

## Unit 3: Online Payment Systems

| Payment Method | Description | Security |
|---------------|-------------|----------|
| Credit/Debit Cards | Visa, Mastercard, Amex | PCI DSS, 3D Secure |
| Digital Wallets | PayPal, Google Pay, Apple Pay | Tokenization |
| Cryptocurrency | Bitcoin, Ethereum | Blockchain |
| Bank Transfer | Direct debit, wire transfer | Encryption |
| Buy Now Pay Later | Klarna, Afterpay, Affirm | Credit check |
| Mobile Money | M-Pesa, Paytm | PIN/biometric |

**Payment Gateway Flow:**
```
Customer → Checkout → Payment Gateway → Processor → Bank
    ↑                                                │
    └──────────────── Successful ────────────────────┘
```

## Unit 4: E-Commerce Security

| Security Concern | Solution |
|-----------------|----------|
| Data theft | SSL/TLS encryption (HTTPS) |
| Payment fraud | 3D Secure, CVV, address verification |
| Phishing | Email authentication (SPF, DKIM, DMARC) |
| SQL injection | Parameterized queries, input validation |
| XSS attacks | Output encoding, CSP headers |
| Session hijacking | Secure cookies, HTTPS only |
| DDoS | CDN, rate limiting, WAF |

**PCI DSS Compliance:**
- Protect cardholder data
- Encrypt transmission
- Vulnerability management
- Access control
- Regular monitoring
- Security policy

## Unit 5: E-Commerce Marketing

**Digital Marketing for E-Commerce:**
- SEO for product pages
- PPC (Google Shopping Ads)
- Social media marketing (Instagram Shopping, Facebook Shop)
- Email marketing (abandoned cart recovery, product recommendations)
- Content marketing (product reviews, how-to guides)
- Influencer marketing
- Affiliate marketing

**Conversion Optimization:**
- Product page optimization
- Checkout simplification
- Mobile responsiveness
- A/B testing
- Trust signals (reviews, security badges)
- Social proof

## Unit 6: E-Commerce Platform Development

**Platform Options:**
- **SaaS:** Shopify, BigCommerce (hosted, subscription)
- **Self-hosted:** WooCommerce (WordPress), Magento (customizable)
- **Custom:** Built from scratch (flexible, expensive)
- **Marketplace:** Multi-vendor platforms

**Key Features:**
- Product catalog with categories
- Shopping cart
- Checkout process
- Payment integration
- Order management
- Inventory management
- Customer accounts
- Admin dashboard
- Analytics and reporting

## Unit 7: Legal and Ethical Issues

**Legal Considerations:**
- Privacy policies and data protection (GDPR, CCPA)
- Terms of service
- Intellectual property (trademarks, copyrights)
- Tax compliance (sales tax, VAT)
- Consumer protection laws
- Accessibility compliance (WCAG)

**Ethical Issues:**
- Data privacy and consent
- Price discrimination
- Fake reviews
- Counterfeit products
- Environmental impact (packaging, shipping)
- Labor practices in fulfillment

---

## Important for TU Exams

**Short Answer Questions:**

**Q1. Differentiate between B2C, B2B, and C2C e-commerce.**

B2C (Business-to-Consumer) involves businesses selling to individual consumers (Amazon). B2B involves transactions between businesses (Alibaba). C2C involves consumers selling to other consumers (eBay). B2C focuses on user experience, B2B on efficiency, C2C on trust/safety.

**Q2. What is a payment gateway? Explain the transaction flow.**

A payment gateway is a service that authorizes and processes online payments. Flow: Customer enters payment info → Gateway encrypts and sends to processor → Processor contacts card network → Issuing bank approves/declines → Response sent back to customer.

**Q3. Explain PCI DSS compliance.**

PCI DSS (Payment Card Industry Data Security Standard) is a set of security requirements for handling credit card data. Includes encryption, access control, monitoring, and regular security testing. Required for all businesses processing credit cards.

**Q4. What are the key factors for e-commerce conversion optimization?**

Fast loading speed, mobile responsiveness, clear product images/descriptions, customer reviews, simple checkout (minimize steps), multiple payment options, trust signals (SSL, security badges), clear CTAs, and social proof.

---

## References

1. Laudon, K.C. & Traver, C.G. (2021). *E-Commerce: Business, Technology, Society*. Pearson.
2. Chaffey, D. (2019). *Digital Business and E-Commerce Management*. Pearson.
3. Schneider, G.P. (2020). *Electronic Commerce*. Cengage Learning.
4. Turban, E. et al. (2018). *Electronic Commerce: A Managerial and Social Networks Perspective*. Springer.
5. PCI Security Standards Council. https://www.pcisecuritystandards.org/
