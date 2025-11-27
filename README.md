# 🐕 Dog Gallery Web App - Complete Setup Guide

A professional, feature-rich web application that displays dog breeds and images using the **Dog CEO API** with a **FastAPI backend** for persistent storage.

## 📋 Project Files

You need **3 files** in the same folder:

1. **`app.py`** - FastAPI backend server (Python)
2. **`requirements.txt`** - Python dependencies
3. **`index.html`** - Frontend (HTML/CSS/JavaScript)

---

## 🚀 Quick Start

### Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run the Backend Server

```bash
python app.py
```

You should see:
```
🚀 Starting Dog Gallery API...
📍 Server running at http://localhost:8000
📚 API Docs at http://localhost:8000/docs
```

### Step 3: Open the Frontend

Open **`index.html`** in your web browser:
- Simply double-click `index.html`, OR
- Use Live Server in VS Code, OR
- Use `python -m http.server 8001` and go to `http://localhost:8001`

---

## ✅ Features Implemented

### Requirement 1: Dog Breed Listing Page ✓
- Fetches all dog breeds from Dog CEO API
- Responsive grid layout
- Search bar to filter breeds by name
- Pagination (12 items per page)

### Requirement 2: Breed Detail Modal/Page ✓
- Click any breed to view images
- Fetch images from Dog CEO API
- Display images in gallery (10 initial load)
- Pagination for images
- Direct URL access: `?breed=hound&img=3`

### Requirement 3: Like Feature (Persistent) ✓
- ❤️ Like button for each image
- **Backend API Endpoints:**
  - `POST /api/likes` - Like an image
  - `DELETE /api/likes` - Unlike an image
  - `GET /api/likes` - Get all liked images
- Data persisted in SQLite database
- Fallback to localStorage if API unavailable
- "Liked Images" section in navbar

### Requirement 4: Share Feature ✓
- 📤 Share button for each image
- Web Share API if available
- Fallback to clipboard copy
- Shareable URLs: `/breed/hound?img=3`
- Toast notifications for feedback

### Requirement 5: Recently Viewed Breeds ✓
- Tracks last 5 breeds visited
- **Backend API Endpoints:**
  - `POST /api/viewed` - Track viewed breed
  - `GET /api/viewed` - Get recent breeds
- Horizontal scroll view on homepage
- Persisted in SQLite database
- Fallback to localStorage

### Requirement 6: Filter & Sort Options ✓
- **Filters:**
  - All Breeds
  - Liked Breeds (only breeds with liked images)
  - Recently Viewed
- **Sorting:**
  - Alphabetically A-Z
  - Reverse Z-A
  - Most Liked (by count)

### Requirement 7: Error & Loading Handling ✓
- Loading spinners during API calls
- Error boundaries with retry buttons
- Graceful empty state messages
- Offline mode detection
- API connection status indicator

### Requirement 8: Advanced UX Expectations ✓
- Fully responsive (mobile, tablet, desktop)
- Clean, modern design with proper spacing
- Hover effects & smooth transitions
- Modal dialogs for breed details
- Toast notifications for actions
- Keyboard accessibility
- Image zoom on click

### Requirement 9: Bonus Features ✓
- 🌙 Dark mode toggle (persistent in localStorage)
- 🔍 Image zoom modal
- Clean, documented code
- Production-ready error handling
- API health check endpoint
- Statistics endpoint

---

## 🔌 API Endpoints

### Health Check
```
GET /api/health
Response: {"status": "ok", "message": "API is running"}
```

### Like Endpoints
```
POST /api/likes
Body: {"breed": "hound", "image_index": 0, "image_url": "..."}
Response: {"id": 1, "breed": "hound", "image_index": 0, ...}

DELETE /api/likes
Body: {"breed": "hound", "image_index": 0}

GET /api/likes
Response: {"likes": [...]}
```

### Recently Viewed Endpoints
```
POST /api/viewed
Body: {"breed": "hound"}

GET /api/viewed
Response: {"viewed_breeds": [...]}
```

### Statistics
```
GET /api/stats
Response: {"total_likes": 10, "total_breeds_with_likes": 5, "total_breeds_viewed": 8}
```

---

## 💾 Database

**SQLite Database:** `dog_gallery.db` (auto-created)

### Tables
- **`liked_images`** - Stores all liked images with metadata
- **`viewed_breeds`** - Stores recently viewed breeds with timestamps

---

## 🎨 Frontend Features

### Dark Mode
- Toggle with 🌙 button in navbar
- Persisted in localStorage
- Smooth transitions

### Responsive Design
- **Desktop** (1400px+): Full grid layout
- **Tablet** (768px): Adjusted grid and spacing
- **Mobile** (480px): Single column, optimized buttons

### API Mode Detection
- **Online Mode**: Uses FastAPI backend for persistent storage
- **Offline Mode**: Falls back to localStorage automatically
- Status indicator in bottom-left corner

---

## 📂 Project Structure

```
dog-gallery/
├── app.py                  # FastAPI backend
├── requirements.txt        # Python dependencies
├── index.html             # Frontend (HTML/CSS/JavaScript)
├── dog_gallery.db         # SQLite database (auto-created)
└── README.md              # This file
```

---

## 🛠️ Technology Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - ORM for database
- **SQLite** - Lightweight database
- **Uvicorn** - ASGI server
- **CORS** - Cross-Origin Resource Sharing

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with CSS variables
- **JavaScript (ES6+)** - Interactive features
- **Fetch API** - API communication

### External APIs
- **Dog CEO API** - Dog breed and image data

---

## 🚨 Troubleshooting

### Issue: "Module not found: fastapi"
**Solution:**
```bash
pip install -r requirements.txt
```

### Issue: "Connection refused" or API not working
**Solution:**
1. Make sure `app.py` is running: `python app.py`
2. Check if port 8000 is already in use
3. Change port in app.py: `uvicorn.run(app, host="0.0.0.0", port=8001)`

### Issue: Frontend shows "Offline Mode"
**Solution:**
- This is normal if backend is not running
- App works fine in offline mode using localStorage
- Start backend server to enable persistent database storage

### Issue: Images not loading
**Solution:**
- Check internet connection (needs Dog CEO API access)
- Try refreshing the page
- Use browser DevTools to check console for errors

---

## 📝 API Documentation

Interactive API docs available at: **http://localhost:8000/docs**

This provides a Swagger UI to test all endpoints directly!

---

## 🔐 Security Notes

- CORS is enabled for all origins (suitable for development)
- For production, restrict CORS to your domain:
```python
allow_origins=["https://yourdomain.com"]
```

---

## 📦 Deployment Options

### Option 1: Local Development
- Run `python app.py` for backend
- Open `index.html` in browser for frontend

### Option 2: Deploy Backend (Heroku/Railway/Render)
```bash
pip freeze > requirements.txt
git push heroku main
```

### Option 3: Deploy Frontend (GitHub Pages/Netlify)
- Upload `index.html` to GitHub Pages
- Update `API_BASE_URL` in HTML to your backend URL

---

## ✨ Future Enhancements

- [ ] User authentication and profiles
- [ ] Social sharing with image preview
- [ ] Advanced filters (by sub-breed, size, etc.)
- [ ] Image upload for custom galleries
- [ ] Rating system for breeds
- [ ] PWA support for offline usage
- [ ] Unit tests for backend
- [ ] Background image prefetching

---

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Review API docs at `/docs`
3. Check browser console for errors (F12)
4. Verify all three files are in the same directory

---

**Made with ❤️ for dog lovers! 🐕**

Happy exploring! 🎉
