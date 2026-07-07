from collections import Counter
from fastapi import FastAPI, Request, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["POST", "OPTIONS"],
    allow_headers=["*"],
)

API_KEY = "ak_x0cc50zbn8qjo9ek8213dxu8"
EMAIL = "24f1002692@ds.study.iitm.ac.in"


@app.post("/analytics")
async def analytics(request: Request, x_api_key: str | None = Header(default=None)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid or missing API key")

    body = await request.json()
    events = body.get("events", [])

    total_events = len(events)
    unique_users = len({e.get("user") for e in events})

    positive_totals = Counter()
    for e in events:
        amount = e.get("amount", 0)
        if amount > 0:
            positive_totals[e.get("user")] += amount

    revenue = sum(positive_totals.values())
    top_user = max(positive_totals, key=positive_totals.get) if positive_totals else None

    return JSONResponse({
        "email": EMAIL,
        "total_events": total_events,
        "unique_users": unique_users,
        "revenue": round(revenue, 2),
        "top_user": top_user,
    })