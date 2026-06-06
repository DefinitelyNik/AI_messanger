from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello World."}

@app.get("/about")
def about():
    raise HTTPException(status_code=404, detail="About page was not created yet")

@app.get("/login")
def login():
    raise HTTPException(status_code=404, detail="Login page was not created yet")

@app.get("/register")
def register():
    raise HTTPException(status_code=404, detail="Register page was not created yet")

#Должна быть реализована по-другому, ведь у нас не 1 профиль на всех пользователей, а
#множество профилей, которые открываются в зависимости от id и т.п.
@app.get("/profile")
def profile():
    raise HTTPException(status_code=404, detail="Profile page was not created yet")