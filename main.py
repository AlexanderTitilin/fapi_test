import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
import datetime
app = FastAPI()


class Task(BaseModel):
    id: int
    title: str = Field("default", min_length=1, max_length=60)
    done: bool
    created_at: datetime.datetime


tasks = []


@app.post("/tasks", status_code=201)
def add_task(task: Task):
    for t in tasks:
        if t.id == task.id:
            raise HTTPException(status_code=422)
    tasks.append(task)
    return task


@app.get("/tasks")
def get_tasks(done: Optional[bool] = None):
    if done is None:
        return tasks
    return [task for task in tasks if task.done == done]


@app.get("/task/{id}")
def get_task(id: int):
    for task in tasks:
        if task.id == id:
            return task
    raise HTTPException(status_code=404)


@app.patch("/task/{id}")
def patch_task(id: int, title: Optional[str] = None, done: Optional[bool] = None):
    for task in tasks:
        if task.id == id:
            if title is not None:
                task.title = title
            if done is not None:
                task.done = done
            return task
    raise HTTPException(status_code=404)


@app.delete("/task/{id}")
def del_task(id: int):
    for i, task in enumerate(tasks):
        if task.id == id:
            del tasks[i]
            return
    raise HTTPException(status_code=404)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=5000)
