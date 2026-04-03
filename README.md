<div align="center">

```
 ██████╗██████╗ ██╗   ██╗██████╗ ████████╗ ██████╗     █████╗ ██████╗ ██╗
██╔════╝██╔══██╗╚██╗ ██╔╝██╔══██╗╚══██╔══╝██╔═══██╗   ██╔══██╗██╔══██╗██║
██║     ██████╔╝ ╚████╔╝ ██████╔╝   ██║   ██║   ██║   ███████║██████╔╝██║
██║     ██╔══██╗  ╚██╔╝  ██╔═══╝    ██║   ██║   ██║   ██╔══██║██╔═══╝ ██║
╚██████╗██║  ██║   ██║   ██║        ██║   ╚██████╔╝   ██║  ██║██║     ██║
 ╚═════╝╚═╝  ╚═╝   ╚═╝   ╚═╝        ╚═╝    ╚═════╝    ╚═╝  ╚═╝╚═╝     ╚═╝
```

### 🪙 A blazing-fast REST API to track cryptocurrency prices — built with love, logic & Python.

<br/>

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-Validation-E92063?style=for-the-badge&logo=pydantic&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)

<br/>

</div>

---

## 🌌 What Is This?

> **Crypto API** is a lightweight yet powerful backend service that lets you **store, retrieve, update, and delete cryptocurrency price data** — all through clean REST endpoints, validated data models, and a persistent SQLite database.

Whether you're a hobbyist tracking your favourite coins or a developer building a crypto dashboard, this API serves as your solid backend foundation. ⚡

---

## ✨ Features at a Glance

| ⚙️ Feature | 📋 Description |
|---|---|
| 🚀 **FastAPI Framework** | Asynchronous, lightning-fast Python web framework |
| 🔐 **Pydantic Validation** | Auto-validates coin names (letters only) and prices (must be > 0) |
| 🗃️ **SQLite Storage** | Zero-config persistent local database — no setup needed |
| 📄 **Auto Docs** | Swagger UI built-in at `/docs` — test API without any tools |
| 🧹 **Clean Architecture** | Modular `get_db()` helper, tidy route separation |
| 💥 **Error Handling** | Graceful exception catching on every endpoint |

---

## 🗂️ Project Structure

```
crypto-api/
│
├── main.py          # 🧠 Core application — routes, models, DB logic
├── crypto.db        # 🗃️ SQLite database (auto-created on first run)
└── README.md        # 📖 You are here!
```

---

## 🛠️ Tech Stack

```python
language   = "Python 3.11+"
framework  = "FastAPI"
database   = "SQLite3 (built-in)"
validation = "Pydantic v2"
server     = "Uvicorn (ASGI)"
```

---

## 🚀 Getting Started

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/crypto-api.git
cd crypto-api
```

### 2️⃣ Install Dependencies

```bash
pip install fastapi uvicorn pydantic
```

### 3️⃣ Run the Server

```bash
uvicorn main:app --reload
```

> 🟢 Server starts at: `http://127.0.0.1:8000`  
> 📜 Swagger Docs at: `http://127.0.0.1:8000/docs`

---

## 📡 API Endpoints

### ➕ `POST /add` — Add a Coin

Add a new cryptocurrency with its price.

**Request Body:**
```json
{
  "coin": "bitcoin",
  "price": 65000.00
}
```

**Response:**
```json
{
  "message": "Data stored successfully",
  "data": {
    "coin": "bitcoin",
    "price": 65000.0
  }
}
```

> ✅ Coin name is auto-converted to **lowercase**  
> ✅ Only **alphabetic** coin names accepted  
> ✅ Price must be **greater than 0**

---

### 📋 `GET /all` — Get All Coins

Fetch every coin stored in the database.

**Response:**
```json
[
  { "coin": "bitcoin", "price": 65000.0 },
  { "coin": "ethereum", "price": 3200.0 },
  { "coin": "doge", "price": 0.05 }
]
```

---

### 🔍 `GET /get?coin=bitcoin` — Get a Specific Coin

Search for a single coin by name.

**Response (Found):**
```json
{
  "coin": "bitcoin",
  "price": 65000.0
}
```

**Response (Not Found):**
```json
{
  "message": "Coin not found"
}
```

---

### 🗑️ `DELETE /delete/{coin}` — Delete a Coin

Remove a coin from the database permanently.

```bash
DELETE /delete/bitcoin
```

**Response:**
```json
{
  "message": "Coin deleted successfully"
}
```

---

## 🧪 Live Testing via Swagger

FastAPI gives you a **free interactive UI** to test every endpoint!

1. Start the server: `uvicorn main:app --reload`
2. Open your browser: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
3. Click any endpoint → **"Try it out"** → Fill values → **"Execute"**

No Postman. No curl. Just pure magic. 🪄

---

## 🔐 Data Validation Rules

The API uses **Pydantic** to protect your database from bad data:

```
Coin Name  →  Must be letters only (no numbers, symbols)
             Minimum 2 characters
             Auto-lowercased before storage

Price      →  Must be a positive float (greater than 0)
             Rejects zero and negative values
```

**Example of a rejected request:**
```json
{ "coin": "BTC123", "price": -500 }
// ❌ Error: Coin must contain only letters | Price must be > 0
```

---

## 🗃️ Database Schema

```sql
CREATE TABLE IF NOT EXISTS crypto (
    coin  TEXT,   -- Coin name (lowercase)
    price REAL    -- Current price in USD
);
```

> 💡 The database file `crypto.db` is **auto-created** on first run. No manual setup needed!

---

## 🔮 Roadmap — What's Coming Next?

- [ ] 🕐 **Timestamps** — Track when each price was added
- [ ] 📈 **Price History** — Store multiple prices per coin over time
- [ ] 🔑 **Unique Constraint** — One entry per coin (no duplicates)
- [ ] 🌐 **Live Price Sync** — Fetch real prices from CoinGecko API
- [ ] 🔒 **Auth Layer** — API key protection
- [ ] 🐳 **Docker Support** — One-command deployment
- [ ] ☁️ **Deploy to Railway/Render** — Make it live on the internet

---

## 👨‍💻 Author

<div align="center">

**Built with 🔥 by Jay Doliya**

[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?style=for-the-badge&logo=github)](https://github.com/JD-Coder0129)

*"Code is poetry. APIs are its grammar."*

</div>

---

## 📄 License

This project is licensed under the **MIT License** — free to use, modify, and share.

---

<div align="center">

### ⭐ If this project helped you, drop a star! It means the world. ⭐

`#FastAPI` `#Python` `#CryptoAPI` `#SQLite` `#REST` `#Pydantic` `#BackendDevelopment` `#OpenSource` `#WebAPI` `#CryptoCurrency` `#PythonProject` `#APIDesign` `#BeginnerFriendly` `#100DaysOfCode` `#BuildInPublic`

</div>
