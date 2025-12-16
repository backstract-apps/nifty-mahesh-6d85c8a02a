

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-9559f8e10da6474cb8ecd5dee434a9be-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjU5MDkyMDYsInAiOnsicm9hIjp7Im5zIjpbIjU1YTk3NjY4LTlkZWUtNDAzZC1iZDdjLTEyODM5NDFhYWJjZiJdfSwicnciOnsibnMiOlsiNTVhOTc2NjgtOWRlZS00MDNkLWJkN2MtMTI4Mzk0MWFhYmNmIl19fSwicmlkIjoiMGIzYTU3NjctNGZjOS00NjU1LTkzM2MtODVjN2EyMzBiYWJmIn0.osFC5b3WEM6o272yo14alUgg4zgBB0dPVnWbt6bECNcfBrBdO1Jn63m2BTt4Cc-ooonFYXbchkr0uZCZ5_gHDw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

