from fastapi import FastAPI


app= FastAPI(title="welcome to  note Hub Platform")


@app.post("/",tags=["Note"])
def testing():
    return {
        "message":"welcome to note hub platform"
    }

@app.get("/read_one/{note_id}",tags=["Note"])
def read_single():
    return {
        "message":"notes available"
    }

@app.get("/read all",tags=["Note"])
def read_all():
    return {
        "message":"all notes available"
    }

@app.put("/update/{note_id}",tags=["Note"])
def update():
    return {
        "message":"note updated succesfuly"
    }

@app.delete("/{note_id}",tags=["Note"])
def delete_note():
    return {
        "message":"note deleted succesfuly"
    }

