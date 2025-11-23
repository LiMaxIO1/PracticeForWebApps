from fastapi import FastAPI, Response
from fastapi.responses import HTMLResponse
from fastapi.responses import FileResponse 
# import uvicorn


app = FastAPI()


# @app.get('/')
# def home():
#     html_content = "<h2>Hello ಠ_ಠ This is my HTML page for no reason!</h2>"
#     return HTMLResponse(content = html_content)

# @app.get('/wtf')
# def shit():
#     html_content = "<h2>Hello ಠ_ಠ This is my HTML page for no reason!</h2>"
#     return {'message' : "this is second page youhooo!", 'html': HTMLResponse(content = html_content)}

# @app.get("/less shit")
# def shit2():
#     data = "this is third page!"
#     return Response(content = data, media_type = "text/plain")


# @app.get("/Im working on it!")
# def shit3():
#     return FileResponse("index.html")
# # альтернативный вариант
# @app.get("/Im working on it!_2", response_class=FileResponse)
# def alternative():
#     return "index.html"

# @app.get("/download_shit")
# def shit4():
#     return FileResponse("index.html", filename = "NotViruses", media_type = "application/octet-stream")

# if __name__ == "__main__":
#      uvicorn.run(app:"main:app", reload=True)
 
 
# @app.get("/")
# def root():
#     return FileResponse("index.html")


from fastapi.staticfiles import StaticFiles
 
app.mount("/static", StaticFiles(directory=r"D:\Users\Данил\Desktop\3 Семестр\Dishonored\Final", html=True))
    