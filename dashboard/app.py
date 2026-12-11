
from flask import Flask, render_template, jsonify
import pandas as pd
from pathlib import Path

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "curated" / "curated_insurance_data.parquet"


def load_data():
    return pd.read_parquet(DATA_FILE)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/claims")
def claims():
    df = load_data()

    claims_data = df[
        ["Claim_ID", "Customer_Name", "City", "Policy_Type", "Claim_Amount"]
    ]

    return render_template(
        "claims.html",
        claims=claims_data.to_dict(orient="records"),
        total_claims=len(claims_data)
    )


@app.route("/policies")
def policies():
    df = load_data()

    policy_data = (
        df.groupby("Policy_Type")
        .agg(
            Total_Claim_Amount=("Claim_Amount", "sum"),
            Claims_Count=("Claim_ID", "count"),
            Average_Claim=("Claim_Amount", "mean")
        )
        .reset_index()
    )

    return render_template(
        "policies.html",
        policies=policy_data.to_dict(orient="records"),
        total_policy_types=df["Policy_Type"].nunique(),
        total_claims=len(df),
        total_amount=df["Claim_Amount"].sum()
    )


@app.route("/customers")
def customers():
    df = load_data()

    customer_data = df[
        ["Customer_ID", "Customer_Name", "Gender", "Age", "City"]
    ].drop_duplicates(subset=["Customer_ID"])

    return render_template(
        "customers.html",
        customers=customer_data.to_dict(orient="records"),
        total_customers=customer_data["Customer_ID"].nunique(),
        total_cities=customer_data["City"].nunique(),
        average_age=round(customer_data["Age"].mean(), 1)
    )



@app.route("/api/dashboard-data")
def dashboard_data():

    df = load_data()

    policy_data = (
        df.groupby("Policy_Type")["Claim_Amount"]
        .sum()
        .sort_index()
    )

    city_data = (
        df.groupby("City")["Claim_Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    result = {
        "total_claims": int(len(df)),
        "total_amount": float(df["Claim_Amount"].sum()),
        "total_customers": int(df["Customer_ID"].nunique()),
        "average_claim": float(df["Claim_Amount"].mean()),

        "policy_labels": policy_data.index.tolist(),
        "policy_values": policy_data.values.tolist(),

        "city_labels": city_data.index.tolist(),
        "city_values": city_data.values.tolist()
    }

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
