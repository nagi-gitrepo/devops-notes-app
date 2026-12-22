# DevOps Notes App

A small Flask notes API that I built to practise a complete DevOps workflow with
Git, GitHub, Docker, Docker Hub, Kubernetes and Jenkins.

## What the app does

- GET / returns a hello message and the app version
- GET /health is a health check used by Kubernetes
- GET /notes lists all notes
- POST /notes adds a note (JSON body with a text field)

## How the pipeline works

    code -> GitHub -> Jenkins [Test -> Build image -> Push image -> Deploy] -> Docker Hub -> Kubernetes -> users

1. I push code to GitHub.
2. Jenkins checks GitHub every minute and starts the pipeline when it finds new code.
3. Test: pytest runs. If a test fails, the pipeline stops.
4. Build image: Docker builds an image tagged build-N.
5. Push image: the image is uploaded to Docker Hub.
6. Deploy: Kubernetes does a rolling update to the new image with no downtime.

## Tools used

| Tool | Purpose |
|---|---|
| Git and GitHub | Version control and code hosting |
| Docker and Docker Hub | Packaging the app and storing images |
| Kubernetes (Docker Desktop) | Running 2 copies of the app with health checks |
| Jenkins | Automating test, build, push and deploy |
| pytest | Automatic tests |

## Project files

- app.py: the Flask app
- test_app.py: automated tests
- Dockerfile: how the image is built
- Jenkinsfile: the pipeline definition
- k8s/deployment.yaml and k8s/service.yaml: Kubernetes configuration

## Run it locally

    python3 -m venv .venv
    . .venv/bin/activate
    pip install -r requirements.txt
    python app.py

## What I learned

- Why automated tests protect a pipeline from bad code
- How Docker images and tags work
- How Kubernetes keeps apps running with replicas and health checks
- How rolling updates and rollbacks avoid downtime
- How Jenkins turns a git push into a deployment

Author: nagi-gitrepo
