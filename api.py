"""
U.T.A.H. API — Transmutation, Universal SDK Gateway, Immortal Server wrapper.
Deploy: uvicorn api:app --host 0.0.0.0 --port 8080
"""

from typing import Any, Dict, Optional

from fastapi import FastAPI, Header
from pydantic import BaseModel, Field

from main import gateway_call, transmute_code

app = FastAPI(
    title="U.T.A.H. Runtime API",
    description=(
        "Auto-healing JavaScript, zero-SDK semantic gateway, "
        "and immortal transaction routing."
    ),
    version="2.0.0",
)


class TransmuteRequest(BaseModel):
    code: str = Field(..., description="JavaScript source to heal and execute")
    context: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Chrono-State payload (cart, user session, etc.)",
    )


class TransmuteResponse(BaseModel):
    status: str
    iterations: int
    healed_code: str
    context: Optional[Dict[str, Any]] = None
    stdout: Optional[str] = None
    error: Optional[str] = None


class GatewayRequest(BaseModel):
    service: str = Field(..., examples=["Stripe", "Twilio", "SendGrid"])
    action: str = Field(..., examples=["charge", "sendSMS"])
    payload: Dict[str, Any] = Field(default_factory=dict)


class GatewayResponse(BaseModel):
    status: str
    data: Optional[Dict[str, Any]] = None
    message: Optional[str] = None
    code: Optional[int] = None


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "utah-runtime-api",
        "features": ["transmute", "gateway", "immortal"],
    }


@app.post("/api/v1/transmute", response_model=TransmuteResponse)
def transmute(
    request: TransmuteRequest,
    x_utah_api_key: Optional[str] = Header(default=None, alias="X-Utah-Api-Key"),
):
    result = transmute_code(
        request.code,
        context=request.context,
        api_key=x_utah_api_key,
    )
    return TransmuteResponse(**result)


@app.post("/api/v1/gateway", response_model=GatewayResponse)
def universal_gateway(
    request: GatewayRequest,
    x_utah_api_key: str = Header(..., alias="X-Utah-Api-Key"),
):
    """
    Universal SDK Gateway — replaces NPM API packages with semantic HTTP routing.
    """
    result = gateway_call(
        request.service,
        request.action,
        request.payload,
        x_utah_api_key,
    )
    return GatewayResponse(
        status=result.get("status", "error"),
        data=result.get("data"),
        message=result.get("message"),
        code=result.get("code"),
    )


@app.post("/api/v1/immortal", response_model=TransmuteResponse)
def immortal_gateway(
    request: TransmuteRequest,
    x_utah_api_key: Optional[str] = Header(default=None, alias="X-Utah-Api-Key"),
):
    """
    Immortal API Gateway — heal + Chrono rewind + semantic resolution in one call.
    """
    ctx = request.context or {"transaction_id": "pending", "state": "checkout"}
    result = transmute_code(
        request.code,
        context=ctx,
        api_key=x_utah_api_key,
        max_retries=5,
    )
    return TransmuteResponse(**result)
