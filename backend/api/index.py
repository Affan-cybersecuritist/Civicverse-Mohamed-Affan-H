from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse, JSONResponse
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
import json
import asyncio
from datetime import datetime
import random
import numpy as np

try:
    from .agents.orchestrator import AgentOrchestrator
except ImportError:
    try:
        from agents.orchestrator import AgentOrchestrator
    except Exception:
        AgentOrchestrator = None

app = FastAPI(
    title="CivicVerse API",
    description="Autonomous AI-powered community issue reporting and tracking system",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

orchestrator = None

# Initialize orchestrator safely; if initialization fails (missing API key,
# external SDK issues, etc.) fall back to a dummy orchestrator so the API
# stays up and can be tested without external credentials.
def _init_orchestrator():
    global orchestrator
    if AgentOrchestrator is None:
        orchestrator = None
        return
    try:
        orchestrator = AgentOrchestrator()
    except Exception:
        import logging
        logging.exception("AgentOrchestrator failed to initialize; using dummy.")

        class _DummyOrchestrator:
            async def process_report(self, request_data, file_data=None, filename=None):
                now = datetime.utcnow().isoformat()
                return ReportAnalysisResponse(
                    report_id="mock-0001",
                    timestamp=now,
                    category=(request_data.category or "Unknown") if hasattr(request_data, 'category') else "Unknown",
                    severity=(request_data.urgency_level or 1) if hasattr(request_data, 'urgency_level') else 1,
                    impact_score=50.0,
                    vulnerability_modifier=1.0,
                    proximity_to_transit=0.0,
                    estimated_dimensions={"length": 1.0, "width": 1.0, "height": 1.0},
                    execution_recipe=["no-op"],
                    status="mock",
                    confidence=0.5,
                )

        orchestrator = _DummyOrchestrator()


# Attempt to initialize orchestrator after model definitions
_init_orchestrator()


class CoordinateMarker(BaseModel):
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)
    altitude: Optional[float] = 0.0


class ReportAnalysisRequest(BaseModel):
    coordinates: CoordinateMarker
    description: Optional[str] = None
    category: Optional[str] = None
    urgency_level: Optional[int] = Field(None, ge=1, le=5)


class ReportAnalysisResponse(BaseModel):
    report_id: str
    timestamp: str
    category: str
    severity: int
    impact_score: float
    vulnerability_modifier: float
    proximity_to_transit: float
    estimated_dimensions: Dict[str, float]
    execution_recipe: List[str]
    status: str
    confidence: float


class SpatialStreamData(BaseModel):
    id: str
    coordinates: Dict[str, float]
    severity: int
    color_state: str
    category: str
    timestamp: str
    analytical_insights: Dict[str, Any]
    metadata: Dict[str, Any]


@app.get("/")
async def root():
    return {
        "message": "CivicVerse API - Autonomous Community Issue Tracking",
        "version": "1.0.0",
        "status": "operational",
        "endpoints": {
            "analyze": "/api/v1/report/analyze",
            "spatial_stream": "/api/v1/report/spatial-stream"
        }
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "services": {
            "api": "operational",
            "agents": "operational" if orchestrator else "degraded"
        }
    }


@app.post("/api/v1/report/analyze", response_model=ReportAnalysisResponse)
async def analyze_report(
    coordinates: str = Form(...),
    description: Optional[str] = Form(None),
    category: Optional[str] = Form(None),
    urgency_level: Optional[int] = Form(None),
    file: Optional[UploadFile] = File(None)
):
    """
    Analyze community issue reports using multi-agent AI pipeline.
    Accepts image/video data and coordinate markers for comprehensive analysis.
    """
    try:
        coords_data = json.loads(coordinates)
        coord_marker = CoordinateMarker(**coords_data)
        
        request_data = ReportAnalysisRequest(
            coordinates=coord_marker,
            description=description,
            category=category,
            urgency_level=urgency_level
        )
        
        file_data = None
        if file:
            file_data = await file.read()
        
        analysis_result = await orchestrator.process_report(
            request_data=request_data,
            file_data=file_data,
            filename=file.filename if file else None
        )
        
        return analysis_result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@app.get("/api/v1/report/spatial-stream")
async def spatial_stream():
    """
    Stream dynamic geographic coordinate datasets with real-time severity,
    color-states, and analytical insights for 3D visualization.
    """
    
    async def generate_spatial_data():
        categories = [
            "Infrastructure", "Public Safety", "Environmental", 
            "Transportation", "Utilities", "Sanitation"
        ]
        
        color_states = ["critical", "active", "resolved", "pending"]
        
        base_lat = 40.7128
        base_lon = -74.0060
        
        for i in range(100):
            lat_offset = random.uniform(-0.1, 0.1)
            lon_offset = random.uniform(-0.1, 0.1)
            
            severity = random.randint(1, 5)
            color_state = (
                "critical" if severity >= 4 else
                "active" if severity >= 3 else
                "resolved" if random.random() > 0.7 else "pending"
            )
            
            data_point = {
                "id": f"report-{i:06d}",
                "coordinates": {
                    "latitude": base_lat + lat_offset,
                    "longitude": base_lon + lon_offset,
                    "altitude": random.uniform(0, 100)
                },
                "severity": severity,
                "color_state": color_state,
                "category": random.choice(categories),
                "timestamp": datetime.utcnow().isoformat(),
                "analytical_insights": {
                    "impact_score": round(random.uniform(50, 100), 2),
                    "vulnerability_modifier": round(random.uniform(0.5, 2.0), 2),
                    "proximity_to_transit": round(random.uniform(0.1, 5.0), 2),
                    "estimated_resolution_time": f"{random.randint(1, 72)}h",
                    "affected_population": random.randint(10, 5000)
                },
                "metadata": {
                    "source": "ai_generated",
                    "confidence": round(random.uniform(0.7, 0.99), 2),
                    "agent_version": "gemini-1.5-pro"
                }
            }
            
            yield f"data: {json.dumps(data_point)}\n\n"
            await asyncio.sleep(0.1)
    
    return StreamingResponse(
        generate_spatial_data(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
    )


@app.get("/api/v1/reports")
async def get_reports(
    limit: int = 50,
    offset: int = 0,
    category: Optional[str] = None,
    severity: Optional[int] = None
):
    """
    Retrieve paginated list of reports with optional filtering.
    """
    mock_reports = []
    categories = ["Infrastructure", "Public Safety", "Environmental", "Transportation"]
    
    for i in range(limit):
        mock_reports.append({
            "id": f"report-{offset + i:06d}",
            "category": category if category else random.choice(categories),
            "severity": severity if severity else random.randint(1, 5),
            "status": random.choice(["critical", "active", "resolved", "pending"]),
            "coordinates": {
                "latitude": 40.7128 + random.uniform(-0.1, 0.1),
                "longitude": -74.0060 + random.uniform(-0.1, 0.1)
            },
            "created_at": datetime.utcnow().isoformat(),
            "impact_score": round(random.uniform(50, 100), 2)
        })
    
    return {
        "total": 1000,
        "limit": limit,
        "offset": offset,
        "reports": mock_reports
    }


@app.post("/api/v1/report/{report_id}/status")
async def update_report_status(
    report_id: str,
    status: str = Form(...),
    resolution_notes: Optional[str] = Form(None)
):
    """
    Update the status of a specific report.
    """
    valid_statuses = ["pending", "active", "resolved", "critical", "closed"]
    
    if status not in valid_statuses:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid status. Must be one of: {', '.join(valid_statuses)}"
        )
    
    return {
        "report_id": report_id,
        "status": status,
        "resolution_notes": resolution_notes,
        "updated_at": datetime.utcnow().isoformat(),
        "updated_by": "system"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
