# Juice Bar App Backend (Phase 1 + Phase 2)

This backend uses **Node.js + Express + MongoDB** with an MVC structure.

## Implemented so far

### Phase 1
- Product model + product APIs
- MongoDB connection + server bootstrap

### Phase 2
- User model + user APIs
- Order model + order APIs
- Basic checkout persistence logic (stores orders and decrements stock)

## Setup

```bash
cd juice-bar-app/server
npm install
cp ../.env.example ../.env
```

Then run:

```bash
npm run dev
```

## API Endpoints

### Health
- `GET /api/health`

### Products
- `GET /api/products`
- `GET /api/products/:id`
- `POST /api/products` *(temporary admin/seed endpoint)*

### Users
- `GET /api/users`
- `POST /api/users`

### Orders
- `GET /api/orders`
- `POST /api/orders`

## Example Payloads

### Create Product
```json
{
  "name": "Glow Ginger Shot",
  "price": 5.99,
  "category": "skin",
  "ingredients": ["ginger", "lemon", "turmeric"],
  "benefits": ["supports clear skin", "anti-inflammatory", "immunity boost"],
  "imageUrl": "https://images.example.com/glow-ginger-shot.jpg",
  "stock": 120
}
```

### Create User
```json
{
  "name": "Ava Carter",
  "email": "ava@example.com",
  "goal": "glow",
  "subscription": {
    "isActive": true,
    "frequency": "weekly",
    "goal": "glow"
  }
}
```

### Create Order
```json
{
  "user": "<user_id>",
  "items": [
    {
      "product": "<product_id>",
      "quantity": 2
    }
  ],
  "isSubscription": true,
  "subscriptionFrequency": "weekly",
  "customerGoal": "glow",
  "shippingAddress": {
    "fullName": "Ava Carter",
    "line1": "123 Wellness Ave",
    "city": "Austin",
    "state": "TX",
    "postalCode": "78701",
    "country": "USA"
  }
}
```
