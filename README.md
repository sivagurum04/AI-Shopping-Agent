
# ShopAgent AI — Intelligent Shopping Assistant

An AI-powered shopping assistant that understands natural language shopping requirements, retrieves products from Amazon and Flipkart, recommends relevant products, compares prices, and provides a user-authorized marketplace checkout handoff.

Built using Gemini, LangGraph, FastAPI, React, and MySQL.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![React](https://img.shields.io/badge/Frontend-React-61DAFB)
![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688)
![LangGraph](https://img.shields.io/badge/Agent-LangGraph-green)
![MySQL](https://img.shields.io/badge/Database-MySQL-blue)
![Gemini](https://img.shields.io/badge/LLM-Gemini-purple)
![Status](https://img.shields.io/badge/Status-MVP_Completed-success)

---

## Overview

ShopAgent AI simplifies online shopping by combining
generative AI, agent-based workflows, live product search,
intelligent recommendation algorithms, and conversational
memory.

Instead of manually searching across multiple e-commerce
platforms, users can describe their requirements in natural
language and receive personalized product recommendations
within a unified conversational interface.

The application supports multi-turn conversations,
cross-platform price comparison, persistent chat history,
and secure marketplace redirection after user confirmation.

---

## Problem Statement

Online shoppers often spend significant time searching
multiple e-commerce platforms, comparing prices, filtering
products, and identifying suitable options.

ShopAgent AI addresses these challenges by providing a
single AI-powered interface that understands user
requirements and automates product discovery,
recommendation, and price comparison.

---

## Key Features

- Natural language shopping assistant
- AI-powered structured preference extraction
- Amazon India and Flipkart product search
- Budget-based product filtering
- Brand, model, and feature-based product ranking
- Duplicate product detection
- Cross-platform price comparison
- Multi-turn conversational memory
- Persistent MySQL chat history
- Chat creation, retrieval, renaming, and deletion
- Product purchase confirmation dialog
- Secure marketplace checkout redirection
- In-memory search caching
- API error handling
- Responsive conversational interface
- Dark and light themes

---

## Technology Stack

| Layer | Technologies |
|---|---|
| Programming Languages | Python, JavaScript, SQL |
| Frontend | React, Vite |
| UI Framework | Tailwind CSS, shadcn/ui |
| Icons | Lucide React |
| Backend | FastAPI, Uvicorn |
| Generative AI | Google Gemini |
| Agent Orchestration | LangGraph |
| LLM Integration | LangChain |
| Product Search | SerpApi |
| Database | MySQL |
| Database Connectivity | MySQL Connector Python |
| Data Validation | Pydantic |
| Product Matching | RapidFuzz, Regular Expressions |
| Caching | Python In-Memory Cache |
| Testing | Python Assertions, unittest.mock |
| Version Control | Git, GitHub |
| Development Tools | VS Code, Anaconda, MySQL Workbench |

---

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[React Frontend]
    B <--> C[FastAPI Backend]

    C <--> D[LangGraph Agent]
    C <--> E[Chat Repository]
    E <--> F[(MySQL Database)]

    D --> G[Gemini Preference Extraction]
    D --> H[Product Search Engine]

    H <--> I[Search Cache]
    H --> J[SerpApi]

    J --> K[Amazon India]
    J --> L[Flipkart]

    D --> M[Product Filtering]
    M --> N[Recommendation Ranking]
    N --> O[Price Comparison]

    O --> C
    B --> P[Purchase Confirmation]
    P --> Q[Official Marketplace]
```

---

## AI Agent Workflow

The application uses LangGraph to orchestrate the
shopping recommendation process through multiple
workflow nodes.

```mermaid
flowchart TD
    A([Start]) --> B[Extract Preferences]
    B --> C{Product Category Available?}

    C -->|No| D[Ask Clarifying Question]
    D --> J([End])

    C -->|Yes| E[Search Products]
    E --> F[Filter Products]
    F --> G[Rank Products]
    G --> H[Compare Prices]
    H --> J
```

### Workflow Components

1. Preference Extraction

   Gemini converts natural language user input into
   structured shopping preferences.

2. Preference Validation

   The agent checks whether sufficient information
   is available to perform a product search.

3. Product Discovery

   SerpApi retrieves product listings from Amazon
   India and Flipkart.

4. Product Filtering

   Products are filtered according to budget,
   valid pricing, and accessory exclusion rules.

5. Recommendation Ranking

   Products are ranked using brand relevance,
   model relevance, feature matching, and ratings.

6. Price Comparison

   Similar products across marketplaces are matched
   using fuzzy title matching and specification checks.

7. Response Generation

   Recommendations and available price comparisons
   are returned to the frontend.

8. Persistent Storage

   User messages, assistant responses, and updated
   shopping preferences are stored in MySQL.

---

## Structured Preference Extraction

Example user input:

> Find Samsung Galaxy A16 5G with 128GB storage
> under 20000.

Example extracted preferences:

```json
{
    "category": "smartphone",
    "brand": "Samsung",
    "model": "Galaxy A16",
    "min_price": null,
    "max_price": 20000,
    "features": [
        "5G",
        "128GB storage"
    ],
    "use_case": null
}
```

The extracted preferences are used to construct
search queries and rank retrieved products.

---

## Recommendation Algorithm

The recommendation engine uses a deterministic
weighted scoring mechanism.

| Ranking Factor | Maximum Score |
|---|---:|
| Brand Match | 20 |
| Model Match | 50 |
| Feature Match | 20 |
| Product Rating | 10 |
| Maximum Total | 100 |

Products are sorted in descending order of
their relevance scores.

The top five products are returned to the user.

The scoring mechanism provides explainable
recommendations without relying entirely on
LLM-generated product suggestions.

---

## Cross-Platform Price Comparison

The product matching engine uses:

- Normalized product titles
- Fuzzy string matching
- Brand validation
- Model identification
- Storage specification checks
- RAM specification checks
- Color specification checks
- Duplicate product detection

When potentially equivalent products are available
on both marketplaces, the application displays:

- Marketplace name
- Product price
- Lowest available listed price
- Potential savings
- Product purchase link

Product matching is heuristic. Users should verify
the exact product variant, specifications, seller,
delivery charges, and availability before purchasing.

---

## Persistent Conversational Memory

ShopAgent AI supports multi-turn conversations
using MySQL-backed shopping preferences.

Example conversation:

User:
Find Samsung smartphones under 20000.

Assistant:
Displays relevant smartphone recommendations.

User:
Change my budget to 15000.

Assistant:
Retains the Samsung brand and smartphone category
while updating the maximum budget.

Shopping preferences remain available even after
the backend is restarted.

---

## Database Design

The application uses two primary MySQL tables.

```mermaid
erDiagram
    CHATS ||--o{ MESSAGES : contains

    CHATS {
        char id PK
        varchar title
        json preferences
        timestamp created_at
        timestamp updated_at
    }

    MESSAGES {
        bigint id PK
        char chat_id FK
        enum role
        text content
        json products
        json comparisons
        timestamp created_at
    }
```

### Chats Table

Stores conversation identifiers, chat titles,
shopping preferences, and timestamps.

### Messages Table

Stores user messages, assistant responses,
recommended products, and price comparisons.

The database supports cascade deletion to remove
associated messages when a conversation is deleted.

---

## Search Caching

The application implements an in-memory cache
to reduce repeated external API requests.

Cache configuration:

- Time-to-live: 30 minutes
- Maximum entries: 100
- Cache key: query, budget range, and marketplace
- Failed and empty search results are not cached

For ten identical searches within the cache lifetime,
assuming both marketplaces return cacheable results:

| Without Cache | With Cache |
|---|---|
| 20 search requests | 2 search requests |

This represents a potential 90% reduction in
external product search requests for this scenario.

The cache resets when the backend restarts.

---

## Purchase Confirmation Workflow

```mermaid
flowchart TD
    A[Select Product] --> B[Click Buy Now]
    B --> C[Display Confirmation Dialog]
    C --> D{User Confirms?}
    D -->|No| E[Cancel]
    D -->|Yes| F[Validate Marketplace URL]
    F --> G[Redirect to Official Marketplace]
    G --> H[User Completes Checkout]
```

The application requires explicit user confirmation
before performing the checkout handoff.

ShopAgent AI does not collect marketplace passwords,
payment credentials, or OTPs.

The application does not automatically place orders
or process payments. Users complete purchases on
the official marketplace.

---

## Project Structure

```text
AI-Shopping-Agent/
|
|-- backend/
|   |-- main.py
|   |-- agent.py
|   |-- llm.py
|   |-- schemas.py
|   |-- memory.py
|   |-- database.py
|   |-- chat_repository.py
|   |-- preference_extractor.py
|   |-- product_search.py
|   |-- product_filter.py
|   |-- product_matcher.py
|   |-- recommendation_engine.py
|   |-- cache.py
|   |-- requirements.txt
|   |-- .env.example
|   |-- test_repository.py
|   |-- test_memory.py
|   |-- test_duplicates.py
|   |-- test_cache.py
|   |-- test_search_cache.py
|   |-- test_errors.py
|
|-- frontend/
|   |-- src/
|   |   |-- components/
|   |   |   |-- Header.jsx
|   |   |   |-- Sidebar.jsx
|   |   |   |-- WelcomeScreen.jsx
|   |   |   |-- ChatInput.jsx
|   |   |   |-- ChatMessage.jsx
|   |   |   |-- ProductCard.jsx
|   |   |   |-- PriceComparison.jsx
|   |   |   |-- PurchaseDialog.jsx
|   |   |   |-- ui/
|   |   |-- services/
|   |   |   |-- api.js
|   |   |   |-- chatStorage.js
|   |   |   |-- marketplace.js
|   |   |-- App.jsx
|   |   |-- main.jsx
|   |   |-- index.css
|   |-- public/
|   |-- package.json
|   |-- package-lock.json
|   |-- vite.config.js
|
|-- data/
|-- .gitignore
|-- README.md
```

---

## Installation and Setup

### Prerequisites

- Python 3.12
- Anaconda or Miniconda
- Node.js compatible with the project's Vite version
- npm
- MySQL Server
- Git
- Google Gemini API key
- SerpApi API key

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Shopping-Agent.git

cd AI-Shopping-Agent
```

### 2. Create Python Environment

```bash
conda create -n shopping_env python=3.12 -y

conda activate shopping_env
```

### 3. Install Backend Dependencies

```bash
cd backend

pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file inside the backend directory
using `.env.example` as a reference.

```env
GOOGLE_API_KEY=your_google_api_key
SERPAPI_API_KEY=your_serpapi_api_key

DB_HOST=localhost
DB_PORT=3306
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=shopagent_db
```

API keys and database credentials must never
be committed to version control.

### 5. Configure MySQL Database

Execute the following SQL commands in
MySQL Workbench or another MySQL client.

```sql
CREATE DATABASE IF NOT EXISTS shopagent_db
CHARACTER SET utf8mb4;

USE shopagent_db;

CREATE TABLE IF NOT EXISTS chats (
    id CHAR(36) PRIMARY KEY,
    title VARCHAR(255) NOT NULL DEFAULT 'New Chat',
    preferences JSON,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS messages (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    chat_id CHAR(36) NOT NULL,
    role ENUM('user', 'assistant') NOT NULL,
    content TEXT NOT NULL,
    products JSON,
    comparisons JSON,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (chat_id)
        REFERENCES chats(id)
        ON DELETE CASCADE
);
```

Test the database connection:

```bash
python database.py
```

### 6. Start FastAPI Backend

From the backend directory:

```bash
uvicorn main:app --reload
```

Backend URL:

http://127.0.0.1:8000

Swagger API Documentation:

http://127.0.0.1:8000/docs

### 7. Install Frontend Dependencies

Open a separate terminal.

From the project root:

```bash
cd frontend

npm install
```

### 8. Start React Frontend

```bash
npm run dev
```

Open the application:

http://localhost:5173

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/chat | Process shopping request |
| GET | /api/chats | Retrieve conversations |
| GET | /api/chats/{chat_id}/messages | Retrieve messages |
| PATCH | /api/chats/{chat_id} | Rename conversation |
| DELETE | /api/chats/{chat_id} | Delete conversation |

### Example API Request

POST /api/chat

```json
{
    "message": "Find Samsung smartphones under 20000",
    "thread_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

### Example API Response

Illustrative response structure:

```json
{
    "message": "Here are your recommended products.",
    "search_query": "Samsung smartphone",
    "products": [
        {
            "platform": "flipkart",
            "title": "Samsung Galaxy F07",
            "price": 11999,
            "currency": "INR",
            "rating": 4.2,
            "score": 28.4
        }
    ],
    "comparisons": []
}
```

Actual product results, ratings, prices, and scores
depend on marketplace responses and user preferences.

---

## Testing

The project includes tests for:

- Database CRUD operations
- Persistent shopping preferences
- Duplicate product detection
- Cache operations
- Cache integration
- API timeout handling
- Connection failure handling
- HTTP error handling
- Invalid JSON handling

Run the following commands from the backend directory:

```bash
python test_repository.py
python test_memory.py
python test_duplicates.py
python test_cache.py
python test_search_cache.py
python test_errors.py
```

These tests use local database operations and
mocked external API requests where applicable.

### End-to-End Testing

The MVP has been manually tested across 18
backend, AI agent, and frontend checklist items,
including conversational memory, product
recommendations, price comparison, chat history,
and marketplace redirection.

---

## Example Shopping Queries

- Find smartphones under 20000.
- Recommend laptops under 50000.
- Find Samsung Galaxy A16 5G with 128GB storage.
- Suggest headphones under 3000.
- Change my budget to 15000.
- Find laptops with 16GB RAM and 512GB SSD.
- Recommend smartphones for gaming.

---

## Screenshots

Application screenshots and demonstration
materials will be added here.

---

## Security Considerations

- Environment-based API key management
- Parameterized SQL queries
- Pydantic request validation
- HTTPS marketplace URL validation
- Marketplace domain allowlisting
- Explicit purchase confirmation
- No payment credential collection
- No automatic order placement

The current application is designed for local,
single-user demonstration.

Authentication, authorization, and user-specific
data isolation must be implemented before
public deployment.

---

## Current Limitations

- Product availability depends on SerpApi responses.
- External API usage is subject to provider quotas.
- Product ranking uses heuristic relevance scores.
- Requested features are ranking signals and are
  not guaranteed to be present in every result.
- Price comparison depends on product title and
  specification matching.
- Cached prices may be up to 30 minutes old.
- Search failures and empty results are not fully
  distinguished in the frontend.
- Chat persistence uses separate database transactions.
- The application does not automatically place orders.
- Multi-user authentication is not implemented.

---

## Future Enhancements

- User authentication and authorization
- User-specific chat history
- Product recommendation personalization
- Semantic product matching
- Parallel marketplace searches
- Redis-based distributed caching
- Product price tracking and alerts
- Product review summarization
- Improved recommendation explanations
- Docker-based deployment
- Approved marketplace ordering integrations
- Automated CI/CD pipelines

---

## Learning Outcomes

This project demonstrates practical experience in:

- Generative AI application development
- LLM structured output generation
- LangGraph agent orchestration
- Prompt engineering
- External API integration
- Recommendation system development
- Fuzzy product matching
- REST API development
- Relational database design
- Persistent conversational memory
- Full-stack application development
- Caching and error handling
- Human-in-the-loop confirmation workflows
- Software testing and debugging

---

## Author

**Sivaguru M**

B.E. Computer Science and Engineering

Interested in Artificial Intelligence,
Machine Learning, Generative AI,
and intelligent application development.

---

## Disclaimer

ShopAgent AI is an independent educational
and portfolio project.

It is not affiliated with Amazon, Flipkart,
Google, or SerpApi.

Product prices, availability, ratings, and
marketplace information are subject to change.

Users are responsible for verifying product
information and completing purchases on
the official marketplace.
