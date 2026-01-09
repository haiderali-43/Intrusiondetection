from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="UNSW-NB15 Intrusion Detection API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all (for development)
    allow_credentials=True,
    allow_methods=["*"],  # allow OPTIONS, POST, GET
    allow_headers=["*"],
)


# Load trained components
model = joblib.load("../model/ids_model.pkl")
scaler = joblib.load("../model/scaler.pkl")
encoder = joblib.load("../model/encoder.pkl")



# Feature order MUST match training data
FEATURE_COLUMNS = [
    'dur','proto','service','state','spkts','dpkts','sbytes','dbytes',
    'rate','sttl','dttl','sload','dload','sloss','dloss','sinpkt',
    'dinpkt','sjit','djit','swin','stcpb','dtcpb','dwin','tcprtt',
    'synack','ackdat','smean','dmean','trans_depth','response_body_len',
    'ct_srv_src','ct_state_ttl','ct_dst_ltm','ct_src_dport_ltm',
    'ct_dst_sport_ltm','ct_dst_src_ltm','is_ftp_login','ct_ftp_cmd',
    'ct_flw_http_mthd','ct_src_ltm','ct_srv_dst','is_sm_ips_ports'
]

# Input schema
class TrafficInput(BaseModel):
    data: dict

@app.post("/predict")
def predict_intrusion(input: TrafficInput):
    df = pd.DataFrame([input.data], columns=FEATURE_COLUMNS)

    # Encode categorical columns
    cat_cols = df.select_dtypes(include=["object"]).columns
    df[cat_cols] = encoder.transform(df[cat_cols])

    # Scale
    X = scaler.transform(df)

    # Predict
    pred = model.predict(X)[0]
    prob = model.predict_proba(X)[0][pred]

    return {
        "prediction": int(pred),
        "confidence": round(float(prob), 3),
        "result": "🚨 Attack Detected" if pred == 1 else "✅ Normal Traffic"
    }
