# 🌍 ExploreEase — AI-Powered Travel Planning & Staycation Discovery

ExploreEase is a full-stack travel platform that combines **AI-powered travel assistance, personalized trip planning, destination discovery, and staycation exploration** in one place.

With its integrated **AI Travel Agent**, users can interact through a conversational chat interface, receive personalized travel itineraries, explore destinations, and get smart packing suggestions based on their preferences, budget, and trip requirements.

The platform also enables hosts to showcase and manage their property listings, providing a convenient experience for both travelers and property owners.

## ✨ Key Features

### 🤖 AI Travel Agent
- Integrated conversational AI travel assistant.
- Interact with the agent using natural language.
- Get personalized travel recommendations based on destination, budget, duration, and interests.
- Receive assistance with itinerary generation and travel-related queries.
- Maintain conversation context using chat history.
- Access AI-powered travel assistance directly through the website.

### 🗺️ AI-Powered Trip Planner
- Generate personalized travel itineraries.
- Plan trips according to destination, budget, duration, and preferences.
- Get suggestions for attractions and activities.
- Receive smart packing recommendations based on destination and trip requirements.

### 💰 Budget-Friendly Planning
- Get recommendations tailored to your available budget.
- Organize trips while considering estimated expenses.
- Make informed travel decisions.

### 📍 Destination Discovery
- Explore popular destinations and attractions.
- Discover interesting places and activities around your destination.
- Browse travel options to plan memorable experiences.

### 🏡 Staycation Discovery
- Explore available accommodation options.
- View property details and information.
- Discover suitable stays at your preferred destinations.

### 🔐 Secure Authentication
- User registration and login.
- Authentication for accessing personalized platform features.

### ⭐ Reviews & Ratings
- Share experiences through reviews.
- View ratings and feedback from other travelers.

### 🏠 Host Dashboard
- Allow hosts to add property listings.
- Manage and update accommodation details.
- Showcase properties to potential guests.

## 💡 What Makes ExploreEase Different?

- **AI-Powered Travel Assistance:** An integrated conversational AI travel agent makes trip planning interactive and convenient.
- **One-Stop Travel Solution:** Combines AI trip planning, destination discovery, and staycation exploration.
- **Personalized Recommendations:** Generates travel suggestions according to user preferences.
- **Budget-Conscious Planning:** Helps travelers organize trips according to their available budget.
- **Conversational Experience:** Allows users to communicate with the AI agent using natural language.
- **Traveler and Host Support:** Supports travelers exploring stays and hosts managing their properties.

## 🏗️ AI Travel Agent Architecture

### 🖥️ Backend (AI / Chat Service)

| Layer | Technology |
| :--- | :--- |
| AI Chat API | Python + FastAPI |
| API Endpoint | `http://127.0.0.1:8000/chat` |
| AI/LLM Layer | LLM-powered conversational responses and itinerary generation |
| API Format | REST API with JSON |
| Request Method | POST |
| Request Data | `message` and `history` |
| Response | JSON containing the AI-generated `reply` |

### 🌐 Frontend (Web Application)

| Layer | Technology |
| :--- | :--- |
| Templating | EJS |
| Web Server | Node.js / Express.js |
| Chat Widget | Vanilla JavaScript |
| API Communication | JavaScript Fetch API |
| Markdown Rendering | marked.js |
| HTML Sanitization | DOMPurify |
| Styling | Custom CSS |

### 🔄 How the AI Agent Works

1. User interacts with the AI chat widget.
2. Vanilla JavaScript captures the user's message.
3. Fetch API sends a POST request to the FastAPI backend.
4. The request contains the message and relevant conversation history.
5. FastAPI processes the request and communicates with the LLM.
6. The LLM generates a conversational response or personalized itinerary.
7. FastAPI returns the response in JSON format.
8. marked.js renders Markdown, while DOMPurify sanitizes the HTML.
9. The response is displayed in the chat interface.

## 💻 Tech Stack

| Category | Technologies |
| :--- | :--- |
| Frontend | HTML, CSS, JavaScript, Bootstrap, EJS |
| Web Backend | Node.js, Express.js |
| AI Backend | Python, FastAPI |
| AI Integration | LLM Integration |
| Database | MongoDB |
| API Communication | REST API, JSON, Fetch API |
| Chat Interface | Vanilla JavaScript |
| Markdown Rendering | marked.js |
| HTML Security | DOMPurify |
| Version Control | Git, GitHub |

## 🎯 Project Goal

To simplify the travel experience by bringing **AI-powered conversational assistance, personalized itinerary generation, budget-conscious planning, destination discovery, and accommodation exploration** together into one convenient platform.

## 👩‍💻 Author

**Vasanthi Vuppala**
