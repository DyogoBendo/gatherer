from fastapi import FastAPI
from codeforces import Codeforces
from domain import ContestParticipation

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
origins = [    
    "*", 
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,        
    allow_credentials=True,       
    allow_methods=["*"],          
    allow_headers=["*"],          
)

@app.get("/extract-contest")
async def extract_contest(handle: str, url: str) -> ContestParticipation:
# Simulando um dado que veio do seu scraper/banco
    cf = Codeforces(handle=handle, url=url)
    return cf.get_data()
            