from pydantic import BaseModel

class PeerGroupResponse(BaseModel):
    student_id: int
    group_id: int
