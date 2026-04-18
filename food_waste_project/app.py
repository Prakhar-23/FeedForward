from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime

app = Flask(__name__)
app.secret_key = "food_waste_secret_key_2024"

# In-memory storage (acts like a simple database)
donations = []
requests_list = []

# ──────────────────────────────────────────────
# HOME PAGE
# ──────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html", donations=donations, requests=requests_list)


# ──────────────────────────────────────────────
# DONATE PAGE
# ──────────────────────────────────────────────
@app.route("/donate", methods=["GET", "POST"])
def donate():
    if request.method == "POST":
        food_name    = request.form.get("food_name", "").strip()
        quantity     = request.form.get("quantity", "").strip()
        location     = request.form.get("location", "").strip()
        donor_name   = request.form.get("donor_name", "").strip()
        expiry_date  = request.form.get("expiry_date", "").strip()
        food_type    = request.form.get("food_type", "Other")
        notes        = request.form.get("notes", "").strip()

        # Basic validation
        if not food_name or not quantity or not location or not donor_name:
            flash("Please fill in all required fields.", "error")
            return redirect(url_for("donate"))

        donation = {
            "id":          len(donations) + 1,
            "food_name":   food_name,
            "quantity":    quantity,
            "location":    location,
            "donor_name":  donor_name,
            "expiry_date": expiry_date,
            "food_type":   food_type,
            "notes":       notes,
            "status":      "Available",
            "timestamp":   datetime.now().strftime("%d %b %Y, %I:%M %p"),
        }
        donations.append(donation)
        flash(f"Thank you, {donor_name}! Your donation has been listed successfully.", "success")
        return redirect(url_for("index"))

    return render_template("donate.html")


# ──────────────────────────────────────────────
# REQUEST PAGE
# ──────────────────────────────────────────────
@app.route("/request", methods=["GET", "POST"])
def food_request():
    if request.method == "POST":
        requester_name = request.form.get("requester_name", "").strip()
        food_needed    = request.form.get("food_needed", "").strip()
        quantity       = request.form.get("quantity", "").strip()
        location       = request.form.get("location", "").strip()
        contact        = request.form.get("contact", "").strip()
        people_count   = request.form.get("people_count", "").strip()
        urgency        = request.form.get("urgency", "Normal")

        if not requester_name or not food_needed or not location or not contact:
            flash("Please fill in all required fields.", "error")
            return redirect(url_for("food_request"))

        req = {
            "id":             len(requests_list) + 1,
            "requester_name": requester_name,
            "food_needed":    food_needed,
            "quantity":       quantity,
            "location":       location,
            "contact":        contact,
            "people_count":   people_count,
            "urgency":        urgency,
            "status":         "Open",
            "timestamp":      datetime.now().strftime("%d %b %Y, %I:%M %p"),
        }
        requests_list.append(req)
        flash(f"Request submitted successfully, {requester_name}! We'll connect you with donors.", "success")
        return redirect(url_for("index"))

    return render_template("request.html")


# ──────────────────────────────────────────────
# MARK DONATION AS CLAIMED
# ──────────────────────────────────────────────
@app.route("/claim/<int:donation_id>")
def claim_donation(donation_id):
    for d in donations:
        if d["id"] == donation_id:
            d["status"] = "Claimed"
            flash(f"Donation #{donation_id} marked as claimed!", "success")
            break
    return redirect(url_for("index"))


# ──────────────────────────────────────────────
# DELETE DONATION
# ──────────────────────────────────────────────
@app.route("/delete/<int:donation_id>")
def delete_donation(donation_id):
    global donations
    donations = [d for d in donations if d["id"] != donation_id]
    flash("Donation removed successfully.", "success")
    return redirect(url_for("index"))


# ──────────────────────────────────────────────
# SEED SAMPLE DATA (optional helper)
# ──────────────────────────────────────────────
def seed_data():
    sample_donations = [
        {
            "id": 1, "food_name": "Basmati Rice", "quantity": "10 kg",
            "location": "Sector 12, Noida", "donor_name": "Priya Sharma",
            "expiry_date": "2025-05-01", "food_type": "Grains",
            "notes": "Freshly packed, unopened bags.",
            "status": "Available", "timestamp": "15 Apr 2025, 10:00 AM",
        },
        {
            "id": 2, "food_name": "Assorted Vegetables", "quantity": "5 kg",
            "location": "Lajpat Nagar, Delhi", "donor_name": "Ravi Kumar",
            "expiry_date": "2025-04-20", "food_type": "Vegetables",
            "notes": "Fresh from the market — tomatoes, onions, potatoes.",
            "status": "Available", "timestamp": "16 Apr 2025, 02:30 PM",
        },
        {
            "id": 3, "food_name": "Homemade Dal & Rice", "quantity": "Serves 20",
            "location": "Rohini, Delhi", "donor_name": "Sunita Verma",
            "expiry_date": "2025-04-18", "food_type": "Cooked Food",
            "notes": "Prepared today afternoon. Best consumed within 6 hours.",
            "status": "Claimed", "timestamp": "17 Apr 2025, 04:00 PM",
        },
    ]
    donations.extend(sample_donations)

    sample_requests = [
        {
            "id": 1, "requester_name": "Asha NGO", "food_needed": "Rice & Dal",
            "quantity": "20 kg", "location": "Mayur Vihar, Delhi",
            "contact": "9876543210", "people_count": "50",
            "urgency": "High", "status": "Open",
            "timestamp": "17 Apr 2025, 09:00 AM",
        },
    ]
    requests_list.extend(sample_requests)


if __name__ == "__main__":
    seed_data()
    app.run(debug=True)
