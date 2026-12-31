"""
CineBook - Data Structures Module for College Mini Project
Implements core Data Structures used in the Movie Ticket Booking System:
1. 2D Array / Matrix (Cinema Seating Grid)
2. Hash Map (Seat & Booking O(1) Lookup)
3. Priority Queue / Min-Heap (5-Minute Temporary Seat Lock Expiration)
4. FIFO Queue (Booking Transaction Processing)
5. Doubly Linked List (Booking Audit Trail & Rollback)
"""

import time
import heapq
from collections import deque

class SeatMatrix:
    """
    2D Matrix representation of the cinema theater (5 Rows x 6 Columns = 30 Seats)
    Row Indices: 0 -> A, 1 -> B, 2 -> C, 3 -> D, 4 -> E
    Col Indices: 0 -> 1, 1 -> 2, ..., 5 -> 6
    """
    ROWS = ['A', 'B', 'C', 'D', 'E']
    COLS = 6

    def __init__(self):
        # 5x6 Matrix initialization
        self.grid = [[None for _ in range(self.COLS)] for _ in range(len(self.ROWS))]
        self._initialize_grid()

    def _initialize_grid(self):
        for r_idx, row in enumerate(self.ROWS):
            for c_idx in range(self.COLS):
                code = f"{row}{c_idx + 1}"
                # Row E is Premium (₹350), Row C & D are Standard (₹250), A & B are Economy (₹180)
                price = 350.0 if row == 'E' else (250.0 if row in ['C', 'D'] else 180.0)
                self.grid[r_idx][c_idx] = {
                    "code": code,
                    "row": row,
                    "col": c_idx + 1,
                    "status": "AVAILABLE",  # AVAILABLE, LOCKED, BOOKED
                    "locked_until": None,
                    "locked_by": None,
                    "price": price
                }

    def get_cell(self, row_char, col_num):
        if row_char not in self.ROWS or not (1 <= col_num <= self.COLS):
            return None
        r_idx = self.ROWS.index(row_char)
        c_idx = col_num - 1
        return self.grid[r_idx][c_idx]

    def update_status(self, seat_code, status, locked_until=None, locked_by=None):
        row_char = seat_code[0]
        col_num = int(seat_code[1:])
        cell = self.get_cell(row_char, col_num)
        if cell:
            cell["status"] = status
            cell["locked_until"] = locked_until
            cell["locked_by"] = locked_by
            return True
        return False

    def get_all_seats(self):
        seats = []
        for row in self.grid:
            for seat in row:
                seats.append(seat.copy())
        return seats

    def get_available_count(self):
        count = 0
        now = time.time()
        for row in self.grid:
            for seat in row:
                # Check for expired lock
                if seat["status"] == "LOCKED" and seat["locked_until"] and seat["locked_until"] < now:
                    seat["status"] = "AVAILABLE"
                    seat["locked_until"] = None
                    seat["locked_by"] = None
                if seat["status"] == "AVAILABLE":
                    count += 1
        return count


class SeatHashMap:
    """
    Hash Map for O(1) Instant Seat Lookup by Seat Code (e.g., 'C4' -> Seat Object)
    """
    def __init__(self):
        self.map = {}

    def put(self, seat_code, seat_data):
        self.map[seat_code] = seat_data

    def get(self, seat_code):
        return self.map.get(seat_code)

    def contains(self, seat_code):
        return seat_code in self.map

    def remove(self, seat_code):
        if seat_code in self.map:
            del self.map[seat_code]


class LockExpiryPriorityQueue:
    """
    Min-Heap Priority Queue for managing 5-minute temporary seat lock expirations.
    Stores tuples of (expiration_timestamp, seat_code).
    Allows O(log N) insertion and O(1) peek for next seat lock to expire.
    """
    def __init__(self):
        self.heap = []  # Min-heap of (expiry_time, seat_code, session_id)

    def add_lock(self, seat_code, expiry_timestamp, session_id):
        heapq.heappush(self.heap, (expiry_timestamp, seat_code, session_id))

    def pop_expired(self, current_time=None):
        if current_time is None:
            current_time = time.time()
        expired_seats = []
        while self.heap and self.heap[0][0] <= current_time:
            expiry, code, session_id = heapq.heappop(self.heap)
            expired_seats.append((code, session_id))
        return expired_seats

    def peek_next_expiry(self):
        if self.heap:
            return self.heap[0]
        return None

    def size(self):
        return len(self.heap)


class BookingFIFOQueue:
    """
    FIFO Queue (First In, First Out) for sequential booking requests.
    Prevents race conditions when two users click 'Confirm' simultaneously.
    """
    def __init__(self):
        self.queue = deque()

    def enqueue(self, booking_request):
        self.queue.append(booking_request)

    def dequeue(self):
        if self.queue:
            return self.queue.popleft()
        return None

    def is_empty(self):
        return len(self.queue) == 0

    def size(self):
        return len(self.queue)


class TransactionNode:
    """Node for Doubly Linked List tracking Booking Audit Trail."""
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class BookingHistoryDoublyLinkedList:
    """
    Doubly Linked List for audit logs and rollback/undo operations (Cancellation).
    """
    def __init__(self):
        self.head = None
        self.tail = None
        self.count = 0

    def append(self, transaction_data):
        node = TransactionNode(transaction_data)
        if not self.head:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            node.prev = self.tail
            self.tail = node
        self.count += 1
        return node

    def to_list(self):
        result = []
        curr = self.tail  # Most recent first
        while curr:
            result.append(curr.data)
            curr = curr.prev
        return result
