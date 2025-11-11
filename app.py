import random
from fastapi import FastAPI
import uvicorn
import random

app = FastAPI()
@app.get("/")
def root():
    return({ "message": "hello world" })

@app.get("/flip-coin")

def flip_coin():
    x = random.random()
    val = ""
    if (x > 0.5):
        val = "heads"
    else:
        val = "tails"
    return({ "value":val })

@app.get("/flip-coins")

def flip_coins(count: int):
    if count and count > 0:
        head_count = 0
        tail_count = 0
        while count > 0: 
            x = random.random()
            if (x > 0.5):
                head_count += 1
            else:
                tail_count += 1
            count -= 1
        return({ "heads": head_count, "tails": tail_count})
    else:
        return({ "message": "you need to send valid times" })
    
if __name__ == "__main__":
    uvicorn.run("app:app", port=8000, reload=True)