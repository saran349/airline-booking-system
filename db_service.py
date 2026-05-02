from db_connect import get_connection

# ---------------- USER ----------------
def save_user(user):
    conn = get_connection()
    cursor = conn.cursor()

    query = "INSERT INTO users VALUES (%s, %s, %s, %s)"
    values = (user.user_id, user.name, user.mail, user.phone)

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()


# ---------------- FLIGHT ----------------
def save_flight(flight):
    conn = get_connection()
    cursor = conn.cursor()

    query = "INSERT INTO flights VALUES (%s, %s, %s, %s, %s, %s)"
    values = (
        flight.flight_id,
        flight.flight_no,
        flight.source,
        flight.destination,
        flight.time,
        flight.seat_avai
    )

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()


# ---------------- BOOKING ----------------
def save_booking(booking):
    conn = get_connection()
    cursor = conn.cursor()

    query = "INSERT INTO bookings VALUES (%s, %s, %s, %s, %s)"
    values = (
        booking.booking_id,
        booking.user.user_id,
        booking.flight.flight_id,
        booking.booking_date,
        booking.status
    )

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()


# ---------------- TICKET ----------------
def save_ticket(ticket):
    conn = get_connection()
    cursor = conn.cursor()

    query = "INSERT INTO tickets VALUES (%s, %s, %s, %s)"
    values = (
        ticket.tick_id,
        ticket.booking_id,
        ticket.seat_no,
        ticket.price
    )

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()