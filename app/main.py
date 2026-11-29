
from fastapi import FastAPI

from app.api.routes import (
    business_settings,
    branch_settings,
    branch_working_hours,
    holidays,
    branch_amenities,
    branch_photos,
    staff_shifts,
    attendance,
    leave_requests,
    reviews,
)

app = FastAPI(
    title="Hair Salon API",
    description="Backend API for Hair Salon Management System",
    version="1.0.0"
)

app.include_router(business_settings.router, prefix="/api/v1")
app.include_router(branch_settings.router, prefix="/api/v1")
app.include_router(branch_working_hours.router, prefix="/api/v1")
app.include_router(holidays.router, prefix="/api/v1")
app.include_router(branch_amenities.router, prefix="/api/v1")
app.include_router(branch_photos.router, prefix="/api/v1")
app.include_router(staff_shifts.router, prefix="/api/v1")
app.include_router(attendance.router, prefix="/api/v1")
app.include_router(leave_requests.router, prefix="/api/v1")
app.include_router(reviews.router, prefix="/api/v1")


@app.get("/")
def home():
    return {
        "success": True,
        "message": "Hair Salon API is running"
    }


@app.get("/health")
def health_check():
    return {
        "success": True,
        "message": "API is healthy"
    }
