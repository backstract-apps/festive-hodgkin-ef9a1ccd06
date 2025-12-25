

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-84c56432f997412db9c6ea41c8120daa-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY2NDgwNjQsInAiOnsicm9hIjp7Im5zIjpbIjYwM2FjN2Y5LTc4MDAtNGJkMi05NzlmLTg2OGVlYTYyODMwNiJdfSwicnciOnsibnMiOlsiNjAzYWM3ZjktNzgwMC00YmQyLTk3OWYtODY4ZWVhNjI4MzA2Il19fSwicmlkIjoiNDMwNGJiMWYtMWRiOC00ZTk2LTg5ZmItMzM5MGMwYTc2MmYzIn0.xUIq4uHlMvou_tmhE4yh-NLpKdj_b3nEV5ZHJ-4Irg67kSP8JCLGADTtLCxzgkYG7A9S9VakoFE0P_tzMA77Ag",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

