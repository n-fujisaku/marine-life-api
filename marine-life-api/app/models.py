from pydantic import BaseModel


class MarineLife(BaseModel):
    name: str
    count: int   # ← 追加


# 多様度レスポンス用（追加）
class DiversityResponse(BaseModel):
    species_count: int
    total_individuals: int
    simpson_diversity_index: float