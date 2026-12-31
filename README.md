# 🎬 CineBook – Movie Ticket Booking System
### College Data Structures Mini Project

A desktop website UI and full-stack backend booking system created for college Data Structures mini project demonstration.

---

## 🌟 Highlights & Design Features

- **Cinema Visual Theme**: Dark navy and black background (`#050811`), glowing violet/purple (`#9333ea`) and crimson red (`#e50914`) neon accents.
- **Desktop Website Layout**: Tailored for high-resolution desktop project presentations and college projector screens.
- **4 Complete Screens**:
  1. **Screen 1: Home Page**:
     - CineBook glowing logo & project branding.
     - Custom cinematic poster for **Avengers: Endgame**.
     - Rating (8.4/10 IMDb), duration (3h 01m), and genre badges.
     - Show date selector (Today, Tomorrow, Tue, Wed) and showtimes (10:30 AM, 02:15 PM, 06:00 PM, 09:45 PM).
     - Glowing "Book Tickets" call to action.
  2. **Screen 2: Seat Selection Page**:
     - Curved cinema screen at the top with light projection illumination.
     - 5 rows labelled **A, B, C, D, and E**.
     - 6 numbered seats per row (**30 seats in total**).
     - Color-coded seat states:
       - 🟢 **Green**: Available seats
       - 🔴 **Red**: Booked seats
       - 🟡 **Yellow**: Currently selected seat
       - 🟣 **Violet**: **Temporary Blocked / Locked seat** (5-minute hold)
     - **5-Minute Temporary Seat Lock**: When a user selects a seat, it locks for 300 seconds (`05:00` countdown timer) so nobody else can take it while booking.
     - Real-time available seat counter (`Available: 27 / 30`).
     - "Confirm Booking" and "Cancel Booking" controls.
  3. **Screen 3: Booking Confirmation Page**:
     - Animated checkmark & booking confirmation notice.
     - Digital cinema ticket pass with barcode, reference code, movie name, showtime, and selected row/seat (e.g. `Row C • Seat 4 [C4]`).
     - Itemized price breakdown with 18% Cinema GST & total amount.
     - "Cancel Booking" button and "Back to Home" button.
  4. **Screen 4: Booking Cancelled Page**:
     - Cancellation confirmation notice.
     - **Live Rollback Visualizer**: Demonstrates the booked seat transitioning back to Green (Available).
     - Dynamically incremented available seat count.
     - "Book Again" button.

---

## 📊 Data Structures Used (For College Viva & Presentation)

| Data Structure | Component | Purpose & Time Complexity |
|---|---|---|
| **2D Array / Matrix** | Cinema Seating Grid | Represents the 5 rows $\times$ 6 columns cinema theater (`seats[5][6]`). Fast $O(1)$ index access. |
| **Hash Map / Dictionary** | Seat & Ticket Lookup | Maps seat code (`"C4"`) $\to$ seat details and booking metadata. $O(1)$ average time. |
| **Min-Heap Priority Queue** | 5-Minute Lock Expiry | Stores `(expiry_time, seat_code)` to evict expired temporary locks in $O(\log N)$ time. |
| **FIFO Queue** | Booking Transactions | First-In-First-Out request pipeline preventing race conditions during simultaneous bookings. |
| **Doubly Linked List** | Audit Trail & Rollback | Maintains chronological order of bookings and cancellations for $O(1)$ undo/rollback operations. |

---

## 🚀 How to Run the Project

### Option A: 1-Click Launch (Windows)
Double-click `start.bat` in this folder. It will auto-detect Python or Node.js, start the server, and open your browser at:
```
http://localhost:8000
```

### Option B: Run with Python (Zero Dependencies)
```bash
python backend/server.py
```
Open [http://localhost:8000](http://localhost:8000) in your web browser.

### Option C: Run with Node.js
```bash
node backend/server.js
```
Open [http://localhost:8000](http://localhost:8000) in your web browser.

### Option D: Direct Static Preview (No server needed)
Double-click `frontend/index.html` to open it in Chrome, Edge, or Firefox. The interface includes an offline mock state engine with full functionality.

---

## 📂 Project Directory Structure

```
cinebook-mini-project/
├── backend/
│   ├── server.py              # Python HTTP & REST API server (Standard library, 0 pip install needed)
│   ├── server.js              # Node.js REST API server alternative
│   ├── database.py            # SQLite database schema, seeding & queries
│   └── data_structures.py     # 2D Matrix, HashMap, Priority Queue, FIFO Queue, Doubly Linked List
├── frontend/
│   ├── index.html             # Presentation file containing all 4 screens & screen switcher
│   ├── style.css              # Dark cinema navy/black styling with purple & red neon
│   ├── app.js                 # UI controller, 5-minute timer, REST API client, DS modal
│   └── assets/
│       ├── logo.svg           # CineBook brand logo with filmstrip emblem
│       └── avengers_poster.svg# Theatrical poster for Avengers: Endgame
├── database/
│   └── cinebook.db            # SQLite database storing movies, seats & bookings
├── start.bat                  # 1-click Windows launcher
├── DATA_STRUCTURES_REPORT.md  # Detailed college mini project report & viva Q&A
└── README.md                  # Project documentation
```
