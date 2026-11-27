
from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    UploadFile,
    File,
    Path,
)
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.branch_photos import BranchPhoto
from app.schemas.branch_photos import (
    BranchPhotoCreate,
    BranchPhotoUpdate,
    BranchPhotoResponse,
)
from app.services.storage_service import (
    upload_salon_photo,
    MAX_FILE_SIZE,
)

router = APIRouter(
    prefix="/branch-photos",
    tags=["Branch Photos"]
)


# Upload actual image to Supabase Storage
@router.post(
    "/upload/{branch_id}",
    response_model=BranchPhotoResponse,
    status_code=201
)
async def upload_branch_photo(
    branch_id: int = Path(gt=0),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    file_content = await file.read(MAX_FILE_SIZE + 1)

    try:
        photo_url = upload_salon_photo(
            branch_id=branch_id,
            file_content=file_content,
            content_type=file.content_type or ""
        )

        new_photo = BranchPhoto(
            branch_id=branch_id,
            photo_url=photo_url
        )

        db.add(new_photo)
        db.commit()
        db.refresh(new_photo)

        return new_photo

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=502,
            detail="Photo upload failed. Please try again."
        )

    finally:
        await file.close()


# Existing CRUD endpoints

@router.post("/", response_model=BranchPhotoResponse, status_code=201)
def create_branch_photo(
    photo_data: BranchPhotoCreate,
    db: Session = Depends(get_db)
):
    new_photo = BranchPhoto(
        branch_id=photo_data.branch_id,
        photo_url=str(photo_data.photo_url)
    )

    db.add(new_photo)
    db.commit()
    db.refresh(new_photo)

    return new_photo


@router.get("/{branch_id}", response_model=list[BranchPhotoResponse])
def get_branch_photos(
    branch_id: int,
    db: Session = Depends(get_db)
):
    photos = db.query(BranchPhoto).filter(
        BranchPhoto.branch_id == branch_id
    ).order_by(BranchPhoto.id).all()

    return photos


@router.put("/{photo_id}", response_model=BranchPhotoResponse)
def update_branch_photo(
    photo_id: int,
    photo_data: BranchPhotoUpdate,
    db: Session = Depends(get_db)
):
    photo = db.query(BranchPhoto).filter(
        BranchPhoto.id == photo_id
    ).first()

    if not photo:
        raise HTTPException(
            status_code=404,
            detail="Branch photo not found"
        )

    update_data = photo_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        if key == "photo_url" and value is not None:
            value = str(value)

        setattr(photo, key, value)

    db.commit()
    db.refresh(photo)

    return photo


@router.delete("/{photo_id}", status_code=204)
def delete_branch_photo(
    photo_id: int,
    db: Session = Depends(get_db)
):
    photo = db.query(BranchPhoto).filter(
        BranchPhoto.id == photo_id
    ).first()

    if not photo:
        raise HTTPException(
            status_code=404,
            detail="Branch photo not found"
        )

    db.delete(photo)
    db.commit()

    return None
