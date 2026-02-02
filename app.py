from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

@app.route('/')
def index():
    data = {
        "From": ["Kandhanchavadi", "Kandhanchavadi", "SRP Stop"],
        "To": ["Tidel Park", "T Nagar", "Tidel Park"],
        "Signals": [["S1", "S2"], ["S1"], ["S1", "S2", "S3"]]
    }

    df = pd.DataFrame(data)
    return df.to_html(index=False)

if __name__ == "__main__":
    app.run(debug=True)
