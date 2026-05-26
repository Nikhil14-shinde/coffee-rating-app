import os
import pandas as pd
from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)
CSV_FILE = "coffee_items.csv"

# Enhanced safe-check: Create data if file doesn't exist OR if it is completely empty
if not os.path.exists(CSV_FILE) or os.path.getsize(CSV_FILE) == 0:
    structure = {
        "id": [1, 2, 3, 4],
        "coffee_name": ["Espresso", "Cappuccino", "Latte Macchiato", "Cold Brew"],
        "rating_count": [0, 0, 0, 0]
    }
    df = pd.DataFrame(structure).set_index("id")
    df.to_csv(CSV_FILE)
    print("👉 Database initialized successfully with fresh records!")

@app.route('/')
def index():
    # Reads the data safely now
    coffee_df = pd.read_csv(CSV_FILE, index_col="id")
    return render_template("index.html", coffee_list=coffee_df)

# Step 3: Route to process the rating update [00:27:44]
@app.route('/rate/<int:coffee_id>')
def upvote_coffee(coffee_id):
    # Load data, increment the targeted row's vote count, and save it back
    coffee_df = pd.read_csv(CSV_FILE, index_col="id")
    coffee_df.at[coffee_id, "rating_count"] += 1
    coffee_df.to_csv(CSV_FILE)
    
    # Smoothly redirect the user back to the homepage to see the update instantly
    return redirect(url_for('index'))

if __name__ == "__main__":
    # debug=True allows the app to reload automatically when you save changes in VS Code [00:04:07]
    app.run(debug=True)