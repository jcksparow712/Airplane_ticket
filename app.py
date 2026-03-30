from flask import Flask, render_template, request

app = Flask(__name__)

# Realistic placeholder rates per km per passenger
RATES = {
    'economy': 0.10,
    'business': 0.30,
    'first_class': 0.80
}

def calculate_base_revenue(passengers, distance, rate):
    """Calculates the base revenue for a given class."""
    return passengers * distance * rate

def calculate_surcharge(total_base, total_passengers):
    """Adds a 10% surcharge to the total if total passengers > 300."""
    if total_passengers > 300:
        return total_base * 0.10
    return 0

def calculate_discount(total_base, distance):
    """Subtracts a 5% discount from the total if distance > 5000 km."""
    if distance > 5000:
        return total_base * 0.05
    return 0

def calculate_bonus(aircraft_type, total_passengers):
    """Adds a 100,000 flat bonus if the aircraft is an A380 AND total passengers > 250."""
    if aircraft_type == 'A380' and total_passengers > 250:
        return 100000
    return 0

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Native HTML5 validation ensures these are present and valid, but we cast to int
        economy = int(request.form.get('economy', 0))
        business = int(request.form.get('business', 0))
        first_class = int(request.form.get('first_class', 0))
        distance = int(request.form.get('distance', 0))
        aircraft = request.form.get('aircraft')

        total_passengers = economy + business + first_class
        
        # Base Revenue
        economy_base = calculate_base_revenue(economy, distance, RATES['economy'])
        business_base = calculate_base_revenue(business, distance, RATES['business'])
        first_class_base = calculate_base_revenue(first_class, distance, RATES['first_class'])
        total_base = economy_base + business_base + first_class_base

        # Adjustments
        surcharge = calculate_surcharge(total_base, total_passengers)
        discount = calculate_discount(total_base, distance)
        bonus = calculate_bonus(aircraft, total_passengers)

        final_total = total_base + surcharge - discount + bonus

        breakdown = {
            'economy_base': economy_base,
            'business_base': business_base,
            'first_class_base': first_class_base,
            'total_base': total_base,
            'surcharge': surcharge,
            'discount': discount,
            'bonus': bonus,
            'final_total': final_total,
            'total_passengers': total_passengers,
            'distance': distance,
            'aircraft': aircraft
        }

        return render_template('result.html', breakdown=breakdown)

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, port=3000)
