from pydantic import BaseModel
from typing import Literal

class ReviewSchema(BaseModel):
    review_id: int
    sentiment: Literal["Positive","Negative","Neutral"]
    urgency: Literal["Low","Medium","High"]
    category: str
    summary: str