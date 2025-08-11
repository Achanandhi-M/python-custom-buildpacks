# 🐍 Custom Python Buildpack with Flask Example

This repository demonstrates how to create and use a **custom Cloud Native Buildpacks (CNB)** setup for running a simple Flask application on a **Wolfi-based stack**.

---

## 📂 Project Structure

```
.
├── builder.toml          # CNB builder configuration
├── Dockerfile.build      # Stack build image (with Python + tools)
├── Dockerfile.run        # Stack run image (minimal runtime)
├── flask/                # Example Flask application
│   ├── main.py
│   └── requirements.txt
├── python-buildpack/     # Custom Python buildpack logic
└── readme.md             # This file
```

---

## 🚀 How It Works

1. **Wolfi-based stack**

   * `Dockerfile.build`: Build-time image with Python, pip, and build tools.
   * `Dockerfile.run`: Lightweight run-time image.

2. **Custom Python buildpack**

   * Downloads Python standalone binaries.
   * Installs dependencies from `requirements.txt`.
   * Configures `PYTHONPATH` so installed packages are available at launch.
   * Defines a default `web` process to run `main.py`.

3. **Flask demo app** (`flask/main.py`)

   * Simple API with GET and POST routes.
   * Runs on `0.0.0.0:5000` for container access.

---

## 🛠️ Building the Stack

First, build the **run** and **build** images:

```bash
docker build -t my-wolfi-python-run:latest -f Dockerfile.run .
docker build -t my-wolfi-python-build:latest -f Dockerfile.build .
```

Create the **builder** using `builder.toml`:

```bash
pack builder create my-builder:latest --config ./builder.toml
```

---

## 📦 Building the App

From the repo root, run:

```bash
pack build my-build \
  --builder my-builder:latest \
  --path ./flask
```

This:

* Runs detection with your custom buildpack.
* Installs Python + dependencies.
* Produces an OCI image `my-build`.

---

## ▶️ Running the App

Run the built image, mapping container port 5000 to host port 8080:

```bash
docker run -p 8080:5000 my-build
```

You should see output like:

```
Running on all addresses (0.0.0.0)
Running on http://127.0.0.1:5000
Running on http://172.17.0.2:5000
```

---

## 🌐 Testing the App

### Open in browser:

```
http://localhost:8080
```

### API test with curl:

```bash
curl http://localhost:8080/api
```

### POST request:

```bash
curl -X POST http://localhost:8080/api/post \
  -H "Content-Type: application/json" \
  -d '{"name": "Alice"}'
```

Expected output:

```json
{
  "message": "Data received successfully!",
  "your_data": {
    "name": "Alice"
  }
}
```

---

## ⚠️ Notes

* Port `6000` is blocked in most browsers — use `8080` or similar safe ports.
* This is a **development server** (Flask's built-in). For production, use Gunicorn or another WSGI server..
