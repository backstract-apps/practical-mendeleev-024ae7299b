

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-cb6af1fb1b17412c9aa0c11a588622b7-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzgyMzIwNjYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWUwNmUzLWUzMDEtNzE5Yi1iMjYxLWNhMDU1M2U0Y2U3MiJdfSwicnciOnsibnMiOlsiMDE5ZTA2ZTMtZTMwMS03MTliLWIyNjEtY2EwNTUzZTRjZTcyIl19fSwicmlkIjoiMDg5ZjEzMzUtMjUzYy00Y2UxLTkxNGQtMmQwM2IyYmY4M2Y4In0.YBvJyhEy_7icEK17a7qNAYaXBXkVRLIrZEctf3fIAKfng93jEKnIWhIXSQfdXmAkVXA9RCVlcL-uy9PSzXsxDw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

