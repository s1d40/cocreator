from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Dict
import uuid
from datetime import datetime, timezone

from app.utils.analytics import calculate_viral_score

from app.agents.analytics import analytics_insight_agent
import json

router = APIRouter()

# In-memory storage to simulate the content_analytics table
db_analytics = []

class MetaInsightsData(BaseModel):
    post_id: str
    template_type: str = "Padrão" # e.g., "Futurista", "Tech"
    likes: int = 0
    saves: int = 0
    shares: int = 0
    comments: int = 0
    reach: int = 0

class ContentAnalytics(BaseModel):
    id: str
    post_id: str
    template_type: str
    likes: int
    saves: int
    shares: int
    comments: int
    reach: int
    viral_score: float
    updated_at: datetime

@router.post("/webhook/meta-insights", status_code=201)
def webhook_meta_insights(data: MetaInsightsData):
    viral_score = calculate_viral_score(
        saves=data.saves,
        shares=data.shares,
        comments=data.comments,
        reach=data.reach
    )

    record = ContentAnalytics(
        id=str(uuid.uuid4()),
        post_id=data.post_id,
        template_type=data.template_type,
        likes=data.likes,
        saves=data.saves,
        shares=data.shares,
        comments=data.comments,
        reach=data.reach,
        viral_score=viral_score,
        updated_at=datetime.now(timezone.utc)
    )

    # Simple upsert mechanism based on post_id
    for idx, row in enumerate(db_analytics):
        if row.post_id == data.post_id:
            db_analytics[idx] = record
            return {"status": "updated", "record": record}

    db_analytics.append(record)
    return {"status": "created", "record": record}

@router.get("/conteudo/performance")
def get_performance():
    # 1. Ranking dos carrosséis mais virais
    ranking = sorted(db_analytics, key=lambda x: x.viral_score, reverse=True)

    # 2. Gráfico de retenção/salvamentos por tipo de template
    template_saves = {}
    for record in db_analytics:
        if record.template_type not in template_saves:
            template_saves[record.template_type] = {"total_saves": 0, "count": 0}
        template_saves[record.template_type]["total_saves"] += record.saves
        template_saves[record.template_type]["count"] += 1

    for t_type in template_saves:
        template_saves[t_type]["avg_saves"] = template_saves[t_type]["total_saves"] / template_saves[t_type]["count"]

    # Helper to serialize datetime correctly
    def dump_ranking(rank_list):
        res = []
        for r in rank_list:
            d = r.model_dump()
            d["updated_at"] = d["updated_at"].isoformat()
            res.append(d)
        return res

    # 3. AI Insight
    data_for_ai = {
        "ranking": dump_ranking(ranking[:5]),
        "saves_by_template": template_saves
    }

    insight = "Nenhum dado suficiente para gerar insight."
    if db_analytics:
        try:
            insight_response = analytics_insight_agent.run(str(data_for_ai))
            insight = insight_response
        except Exception as e:
            insight = "Erro ao gerar insight da IA."

    return {
        "ranking": ranking,
        "saves_by_template": template_saves,
        "ai_insight": insight
    }
