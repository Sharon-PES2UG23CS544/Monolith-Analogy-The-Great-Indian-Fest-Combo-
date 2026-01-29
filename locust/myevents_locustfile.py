from locust import HttpUser, task, constant

class MyEventsUser(HttpUser):
    wait_time = constant(1)   # removes random delay overhead

    @task
    def view_my_events(self):
        self.client.get("/my-events", params={"user": "locust_user"})
