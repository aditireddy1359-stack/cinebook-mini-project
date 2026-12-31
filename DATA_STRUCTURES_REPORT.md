# 🎓 CineBook – College Mini Project Report & Viva Guide
## Subject: Data Structures and Algorithms (Mini Project)
### Project Title: CineBook – Online Movie Ticket Booking & Seat Locking System

---

## 1. Project Overview & Problem Statement
In traditional manual ticket counter setups or basic web systems, movie seat reservations often face critical challenges:
1. **Concurrency Conflicts & Double-Booking**: Two customers selecting the same seat simultaneously.
2. **Abandoned Checkouts**: A customer holding a seat indefinitely without completing payment.
3. **Slow Lookup Times**: Inefficient searching across hundreds of seats during high-traffic blockbuster releases.

**CineBook** resolves these problems by pairing classical Data Structures with a persistent SQLite database:
- A **2D Matrix Grid** to map physical theater rows and columns.
- A **5-Minute Temporary Seat Lock** backed by a **Min-Heap Priority Queue** that automatically releases abandoned seats after 300 seconds.
- A **Hash Map** for $O(1)$ constant-time status checks.
- A **FIFO Queue** to serialize booking requests.
- A **Doubly Linked List** to maintain an audit trail and enable instant cancellation rollbacks.

---

## 2. Theoretical & Practical Data Structure Analysis

### A. 2D Array / Matrix (`seats[M][N]`)
- **Dimensions**: 5 Rows (A to E) $\times$ 6 Columns (1 to 6) = 30 total seats.
- **Mapping Logic**:
  - Row index `0 -> 'A'`, `1 -> 'B'`, `2 -> 'C'`, `3 -> 'D'`, `4 -> 'E'`.
  - Column index `c - 1` maps to seat number `c`.
- **Time Complexity**:
  - Direct Seat Access: $O(1)$
  - Full Matrix Scan (computing availability): $O(M \times N)$
- **College Viva Answer**:
  > *"We used a 2D Array because a cinema hall is fundamentally a 2-dimensional spatial grid. Direct indexing `matrix[row_idx][col_idx]` allows instant seat retrieval in $O(1)$ without searching."*

### B. Hash Map / Dictionary (`seatMap`)
- **Key**: String seat code (e.g., `"C4"`, `"A1"`).
- **Value**: Seat object reference containing `price`, `status`, `locked_until`, `booking_id`.
- **Collision Resolution**: Hash table with bucket chaining.
- **Time Complexity**:
  - Average Lookup, Insert, and Update: $O(1)$
  - Worst Case: $O(N)$ (rare with good hash distribution).
- **College Viva Answer**:
  > *"When the customer clicks seat 'C4', we do not need to iterate through all 30 seats. The Hash Map computes `hash("C4")` and retrieves the seat state in $O(1)$ average time."*

### C. Min-Heap Priority Queue (`LockExpiryHeap`)
- **Structure**: Binary Min-Heap storing `(expiry_timestamp, seat_code)`.
- **Purpose**: Implements the **5-Minute Temporary Lock**.
  - When seat `C4` is locked at $T = 100$, its expiry timestamp is set to $T_{expire} = 100 + 300 = 400$.
  - The root of the Min-Heap always stores the seat with the **earliest** expiration timestamp.
- **Time Complexity**:
  - Push Lock: $O(\log K)$ where $K$ is the number of active locks.
  - Peek Next Expiry: $O(1)$
  - Pop Expired Locks: $O(\log K)$
- **College Viva Answer**:
  > *"Instead of continuously scanning all seats to check whose 5 minutes expired, we use a Min-Heap. The seat whose lock is closest to expiring is at the root ($O(1)$ peek). We only evict seats whose timestamp has passed."*

### D. FIFO Queue (`BookingQueue`)
- **Structure**: First-In-First-Out Queue implemented via a doubly linked deque or circular array.
- **Purpose**: Serializes transaction requests to prevent race conditions during high-demand booking surges.
- **Time Complexity**: Enqueue $O(1)$, Dequeue $O(1)$.

### E. Doubly Linked List (`TransactionAuditList`)
- **Nodes**: Contain `event_type` (`LOCKED`, `CONFIRMED`, `CANCELLED`), `booking_id`, `seat_code`, and `timestamp`.
- **Pointers**: `prev` and `next` pointers allow bidirectional traversal.
- **Purpose**: Supports atomic rollback. When a booking cancellation occurs (Screen 4), the system traverses the list, identifies the previous confirmed state, and reverts the seat status in the 2D matrix back to `AVAILABLE`.

---

## 3. Database Schema (SQLite)

### Table 1: `movie`
| Column | Type | Description |
|---|---|---|
| `id` | INTEGER PRIMARY KEY | Movie ID (1 for Avengers: Endgame) |
| `title` | TEXT | Movie Title |
| `rating` | TEXT | IMDb & Age Rating |
| `duration` | TEXT | Duration (3h 01m) |
| `genre` | TEXT | Action / Sci-Fi / Adventure |
| `synopsis` | TEXT | Story Summary |

### Table 2: `seats`
| Column | Type | Description |
|---|---|---|
| `id` | INTEGER PRIMARY KEY | Auto-increment seat ID |
| `seat_code` | TEXT UNIQUE | e.g., 'A1', 'C4', 'E6' |
| `row_label` | TEXT | 'A', 'B', 'C', 'D', 'E' |
| `col_number` | INTEGER | 1 to 6 |
| `price` | REAL | Ticket Price (₹180 - ₹350) |
| `status` | TEXT | `'AVAILABLE'`, `'LOCKED'`, `'BOOKED'` |
| `locked_until` | REAL | Unix timestamp for 5-minute expiry |
| `locked_by` | TEXT | Session identifier |
| `booking_id` | TEXT | Linked Booking reference |

### Table 3: `bookings`
| Column | Type | Description |
|---|---|---|
| `booking_id` | TEXT PRIMARY KEY | Unique ID (e.g. `CB-84920-C4`) |
| `movie_title` | TEXT | Avengers: Endgame |
| `seat_code` | TEXT | Seat reserved |
| `show_date` | TEXT | Show Date |
| `showtime` | TEXT | Showtime |
| `ticket_price` | REAL | Base ticket cost |
| `tax_amount` | REAL | 18% GST / Cess |
| `total_price` | REAL | Final price |
| `status` | TEXT | `'CONFIRMED'` or `'CANCELLED'` |
| `created_at` | TEXT | Timestamp |
| `cancelled_at` | TEXT | Cancellation Timestamp |

---

## 4. Top Viva Questions & Answers

1. **Q: Why does the system lock the seat for 5 minutes instead of booking it immediately?**
   - **A**: *When a customer starts checking out, they need time to review ticket details and submit payment. If we don't lock the seat, someone else could buy it midway. If we lock it indefinitely, an abandoned browser tab would keep the seat unavailable forever. A 5-minute temporary lock strikes the perfect balance.*

2. **Q: What happens when the 5-minute timer hits zero?**
   - **A**: *The Min-Heap Priority Queue and SQLite query detect that `locked_until <= now()`. The seat status automatically reverts from `LOCKED` back to `AVAILABLE` (green), and the available seat count increases.*

3. **Q: How does the cancellation screen work?**
   - **A**: *When the user clicks 'Cancel Booking', the backend marks the booking as `CANCELLED` in the SQLite database and executes a rollback on the 2D Matrix and Hash Map. The seat changes from red (`BOOKED`) to green (`AVAILABLE`), and the available seat count increments.*
