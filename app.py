```python
from flask import Flask, render_template, request, redirect, url_for, jsonify
import pandas as pd
import csv
import os
from datetime import datetime

from checker.rule_checker import rule_check
from utils.diagnosis_engine import DiagnosisEngine


app = Flask(__name__)


# ============================================================
# FILE PATHS
# ============================================================

DATASET_PATH = "dataset/cases.csv"
AI_RESULTS_PATH = "data/ai_results.csv"
HUMAN_REVIEW_PATH = "data/human_review.csv"
RESPONSIBLE_AI_PATH = "responsible_ai/responsible_ai_log.csv"
HISTORY_PATH = "reports/diagnosis_history.csv"


# ============================================================
# CREATE REQUIRED FOLDERS
# ============================================================

os.makedirs("data", exist_ok=True)
os.makedirs("reports", exist_ok=True)
os.makedirs("responsible_ai", exist_ok=True)


# ============================================================
# CREATE HUMAN REVIEW FILE
# ============================================================

if not os.path.exists(HUMAN_REVIEW_PATH):

    with open(
        HUMAN_REVIEW_PATH,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Case_ID",
            "AI_Diagnosis",
            "Review_Status",
            "Human_Correction",
            "Reviewer_Reason",
            "Date"
        ])


# ============================================================
# CREATE DIAGNOSIS HISTORY FILE
# ============================================================

if not os.path.exists(HISTORY_PATH):

    with open(
        HISTORY_PATH,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Case_ID",
            "Date",
            "Symptom",
            "Prediction",
            "Confidence",
            "Reviewer"
        ])


# ============================================================
# LOAD DIAGNOSIS ENGINE
# ============================================================

engine = DiagnosisEngine(DATASET_PATH)


# ============================================================
# HOME PAGE
# ============================================================

@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    rules = None

    if request.method == "POST":

        symptom = request.form.get(
            "symptom",
            ""
        ).strip()

        if symptom:

            # ------------------------------------------------
            # AI DIAGNOSIS
            # ------------------------------------------------

            result = engine.diagnose(symptom)

            # ------------------------------------------------
            # RULE-BASED VALIDATION
            # ------------------------------------------------

            rules = rule_check(symptom)

            # ------------------------------------------------
            # GET CASE ID
            # ------------------------------------------------

            case_id = result.get(
                "Case ID",
                ""
            )

            # ------------------------------------------------
            # SAVE AI RESULT
            # ------------------------------------------------

            file_exists = os.path.exists(
                AI_RESULTS_PATH
            )

            with open(
                AI_RESULTS_PATH,
                "a",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.writer(file)

                if not file_exists:

                    writer.writerow([
                        "Case_ID",
                        "Symptom",
                        "AI_Root_Cause",
                        "Confidence",
                        "Evidence",
                        "Next_Command",
                        "Fix_Steps",
                        "OSI_Layer",
                        "Concept",
                        "Severity",
                        "Date"
                    ])

                writer.writerow([
                    case_id,
                    symptom,
                    result.get(
                        "Root Cause",
                        ""
                    ),
                    result.get(
                        "Confidence",
                        ""
                    ),
                    result.get(
                        "Evidence",
                        ""
                    ),
                    result.get(
                        "Next Command",
                        ""
                    ),
                    result.get(
                        "Fix Steps",
                        ""
                    ),
                    result.get(
                        "OSI Layer",
                        ""
                    ),
                    result.get(
                        "Concept",
                        ""
                    ),
                    result.get(
                        "Severity",
                        ""
                    ),
                    datetime.now().strftime(
                        "%d-%m-%Y %H:%M"
                    )
                ])

            # ------------------------------------------------
            # SAVE DIAGNOSIS HISTORY
            # ------------------------------------------------

            with open(
                HISTORY_PATH,
                "a",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.writer(file)

                writer.writerow([
                    case_id,
                    datetime.now().strftime(
                        "%d-%m-%Y %H:%M"
                    ),
                    symptom,
                    result.get(
                        "Root Cause",
                        ""
                    ),
                    result.get(
                        "Confidence",
                        ""
                    ),
                    "Pending"
                ])

    return render_template(
        "index.html",
        result=result,
        rules=rules
    )


# ============================================================
# DATASET / HISTORY PAGE
# ============================================================

@app.route("/history")
def history():

    if os.path.exists(DATASET_PATH):

        try:
            df = pd.read_csv(
                DATASET_PATH
            )

        except Exception:
            df = pd.DataFrame()

    else:

        df = pd.DataFrame()

    return render_template(
        "history.html",
        table=df.to_html(
            index=False,
            classes="table"
        )
    )


# ============================================================
# HUMAN REVIEW PAGE
# ============================================================

@app.route("/review")
def review():

    if os.path.exists(AI_RESULTS_PATH):

        try:
            df = pd.read_csv(
                AI_RESULTS_PATH
            )

        except Exception:
            df = pd.DataFrame()

    else:

        df = pd.DataFrame()

    if not df.empty:

        ai_results = df.to_dict(
            orient="records"
        )

    else:

        ai_results = []

    return render_template(
        "review.html",
        ai_results=ai_results
    )


# ============================================================
# SUBMIT HUMAN REVIEW
# ============================================================

@app.route(
    "/submit_review",
    methods=["POST"]
)
def submit_review():

    case_id = request.form.get(
        "case_id",
        ""
    )

    ai_diagnosis = request.form.get(
        "ai_diagnosis",
        ""
    )

    review_status = request.form.get(
        "review_status",
        ""
    )

    human_correction = request.form.get(
        "human_correction",
        ""
    )

    reviewer_reason = request.form.get(
        "reviewer_reason",
        ""
    )

    # --------------------------------------------------------
    # SAVE HUMAN REVIEW
    # --------------------------------------------------------

    with open(
        HUMAN_REVIEW_PATH,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            case_id,
            ai_diagnosis,
            review_status,
            human_correction,
            reviewer_reason,
            datetime.now().strftime(
                "%d-%m-%Y %H:%M"
            )
        ])

    return redirect(
        url_for("review")
    )


# ============================================================
# DIAGNOSIS LOGS
# ============================================================

@app.route("/logs")
def logs():

    # --------------------------------------------------------
    # Make sure history file exists
    # --------------------------------------------------------

    if not os.path.exists(HISTORY_PATH):

        with open(
            HISTORY_PATH,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Case_ID",
                "Date",
                "Symptom",
                "Prediction",
                "Confidence",
                "Reviewer"
            ])

    # --------------------------------------------------------
    # Read history safely
    # --------------------------------------------------------

    try:

        df = pd.read_csv(
            HISTORY_PATH
        )

    except pd.errors.ParserError:

        # Existing malformed CSV should
        # not crash the application.

        df = pd.DataFrame(
            columns=[
                "Case_ID",
                "Date",
                "Symptom",
                "Prediction",
                "Confidence",
                "Reviewer"
            ]
        )

    except Exception:

        df = pd.DataFrame(
            columns=[
                "Case_ID",
                "Date",
                "Symptom",
                "Prediction",
                "Confidence",
                "Reviewer"
            ]
        )

    return render_template(
        "history.html",
        table=df.to_html(
            index=False,
            classes="table"
        )
    )


# ============================================================
# DASHBOARD
# ============================================================

@app.route("/dashboard")
def dashboard():

    return render_template(
        "dashboard.html"
    )


# ============================================================
# DASHBOARD DATA API
# ============================================================

@app.route("/api/dashboard-data")
def dashboard_data():

    total = 0
    high_confidence = 0
    high_severity = 0
    pending_reviews = 0

    confidence = {
        "High": 0,
        "Medium": 0,
        "Low": 0
    }

    severity = {
        "High": 0,
        "Medium": 0,
        "Low": 0
    }

    # --------------------------------------------------------
    # READ AI RESULTS
    # --------------------------------------------------------

    if os.path.exists(AI_RESULTS_PATH):

        try:

            df = pd.read_csv(
                AI_RESULTS_PATH
            )

            total = len(df)

            # ------------------------------------------------
            # CONFIDENCE
            # ------------------------------------------------

            if "Confidence" in df.columns:

                for value in df["Confidence"].fillna(""):

                    value = str(
                        value
                    ).strip().title()

                    if value in confidence:

                        confidence[value] += 1

                high_confidence = confidence["High"]

            # ------------------------------------------------
            # SEVERITY
            # ------------------------------------------------

            if "Severity" in df.columns:

                for value in df["Severity"].fillna(""):

                    value = str(
                        value
                    ).strip().title()

                    if value in severity:

                        severity[value] += 1

                high_severity = severity["High"]

        except Exception:

            pass

    # --------------------------------------------------------
    # READ HUMAN REVIEWS
    # --------------------------------------------------------

    if os.path.exists(HUMAN_REVIEW_PATH):

        try:

            review_df = pd.read_csv(
                HUMAN_REVIEW_PATH
            )

            if "Review_Status" in review_df.columns:

                for status in review_df[
                    "Review_Status"
                ].fillna(""):

                    status = str(
                        status
                    ).strip().lower()

                    if status in [
                        "pending",
                        ""
                    ]:

                        pending_reviews += 1

        except Exception:

            pass

    # --------------------------------------------------------
    # RETURN DASHBOARD DATA
    # --------------------------------------------------------

    return jsonify({
        "total": total,
        "high_confidence": high_confidence,
        "high_severity": high_severity,
        "pending_reviews": pending_reviews,
        "confidence": confidence,
        "severity": severity
    })


# ============================================================
# RUN APPLICATION
# ============================================================

if __name__ == "__main__":

    port = int(
        os.environ.get(
            "PORT",
            5000
        )
    )

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )
```
