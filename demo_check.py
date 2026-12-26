from app import app


with app.test_client() as client:
    print("GET /login:", client.get("/login").status_code)
    print("GET /register:", client.get("/register").status_code)

    register_response = client.post(
        "/register",
        data={"username": "demo_user", "password": "demo123"},
        follow_redirects=False,
    )
    print("POST register:", register_response.status_code)

    login_response = client.post(
        "/login",
        data={"username": "demo_user", "password": "demo123"},
        follow_redirects=False,
    )
    print("POST login:", login_response.status_code)
    print("GET dashboard:", client.get("/").status_code)

    add_response = client.post(
        "/tasks",
        data={"title": "Task 9 demo output"},
        follow_redirects=False,
    )
    print("POST add task:", add_response.status_code)
    print(
        "Task rendered:",
        "Task 9 demo output" in client.get("/").get_data(as_text=True),
    )
