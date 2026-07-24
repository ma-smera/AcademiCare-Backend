from fastapi import APIRouter
from schemas.peer_group import PeerGroupResponse
from services.peer_group_service import assign_peer_group

router = APIRouter()

@router.get("/{student_id}", response_model=PeerGroupResponse)
def get_peer_group(student_id: int):
    group_id = assign_peer_group(student_id)
    return PeerGroupResponse(student_id=student_id, group_id=group_id)
