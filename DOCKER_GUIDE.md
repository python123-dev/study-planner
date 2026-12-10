# Dockerize the Study Planner by hand

**Dockerfile** = recipe, **image** = packed meal, **container** = the meal being served.

## Before you start

- Install Docker Desktop and open it. Wait until the engine is running.
- Open a terminal in the project folder (the one with `app.py` and
  `requirements.txt`).
- Check Docker works:

```bash
docker --version
docker info
```

## Step 1: Create `Dockerfile`

The name is exactly `Dockerfile`, with no extension. (In Notepad, choose
"All files" when saving, so it does not become `Dockerfile.txt`.)

```dockerfile
# Start with a small image that has Python 3.12
FROM python:3.12-slim

# Work inside the /app folder
WORKDIR /app

# Copy the list of libraries first, then install them (layer caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the project
COPY . .

# Default port
ENV PORT=8501
EXPOSE 8501

# Start the app
CMD ["sh", "-c", "exec streamlit run app.py --server.address=0.0.0.0 --server.port=${PORT:-8501} --server.headless=true"]
```

## Step 2: Create `.dockerignore`

This lists what Docker must **not** copy into the image.

```text
# Virtual environment
.venv/
venv/

# Python cache
**/__pycache__/
**/*.pyc

# Git
.git/

# Secrets
.streamlit/secrets.toml
**/.env
**/.env.*
```

## Step 3: Build the image

```bash
docker build -t study-planner .
```

`-t` gives the image a name. The final `.` means "use this folder".
The first build takes a minute or two.

```bash
docker images
```

## Step 4: Run a container

```bash
docker run --rm --name study-planner -p 8501:8501 study-planner
```

Open http://localhost:8501.

- `-p 8501:8501` connects your laptop's port to the container's port.
- `--name` gives the container a name.
- `--rm` deletes the container when it stops.

Press `Ctrl+C` to stop.

**Using the Run button in Docker Desktop instead:** click **Run**, open
**Optional settings**, type `8501` in **Host port**, then click **Run**.

## Step 5: Useful commands

```bash
docker ps                      # running containers
docker ps -a                   # all containers
docker logs study-planner      # see the app's messages
docker stop study-planner      # stop the container
docker rm <name>               # delete a stopped container
docker rmi study-planner       # delete the image
```

## Show layer caching

Change one line in `app.py` and build again. The install step shows
`CACHED`, so the build finishes in seconds. Run the container again to see
the change.

## If something goes wrong

| Problem | Fix |
|---|---|
| "failed to connect to the docker API" | Docker Desktop is not running. Open it. |
| Browser says "can't reach this page" | You forgot `-p 8501:8501`. |
| "port is already allocated" | Another container uses 8501. Run `docker ps`, then `docker stop <name>`. |
| "container name is already in use" | Run `docker rm -f study-planner`. |
