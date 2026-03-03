from fastapi import FastAPI, HTTPException
from . import database
from .models import MarineLife, DiversityResponse  # ← DiversityResponse追加

app = FastAPI()

# 起動時にテーブル作成
database.create_table()


@app.get("/")
def root():
    return {"message": "Marine Life API is running"}


@app.get("/marine_life")
def read_all():
    return database.get_all_marine_life()


@app.get("/marine_life/{marine_id}")
def read_one(marine_id: int):
    marine = database.get_marine_life_by_id(marine_id)

    if marine is None:
        raise HTTPException(status_code=404, detail="Not Found")

    return marine


# 🔥 修正：countも受け取る
@app.post("/marine_life")
def create(marine: MarineLife):
    database.create_marine_life(marine.name, marine.count)
    return {"message": "Created successfully"}


# 🔥 PUT追加（count対応）
@app.put("/marine_life/{marine_id}")
def update(marine_id: int, marine: MarineLife):
    database.update_marine_life(marine_id, marine.name, marine.count)
    return {"message": "Updated successfully"}


@app.delete("/marine_life/{marine_id}")
def delete(marine_id: int):
    database.delete_marine_life(marine_id)
    return {"message": "Deleted successfully"}


# 🔥 追加：多様度指数取得
@app.get("/diversity", response_model=DiversityResponse)
def get_diversity():

    marine_list = database.get_all_marine_life()

    if not marine_list:
        return {
            "species_count": 0,
            "total_individuals": 0,
            "simpson_diversity_index": 0
        }

    species_count = len(marine_list)
    total_individuals = sum(row[2] for row in marine_list)

    if total_individuals == 0:
        simpson_index = 0
    else:
        pi_squared_sum = sum(
            (row[2] / total_individuals) ** 2
            for row in marine_list
        )
        simpson_index = 1 - pi_squared_sum

    return {
        "species_count": species_count,
        "total_individuals": total_individuals,
        "simpson_diversity_index": simpson_index
    }