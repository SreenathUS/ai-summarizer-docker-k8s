# 📝 AI Summarizer API (Docker + Kubernetes)

This is a demo project to showcase **AI + Docker + Kubernetes**.  
It’s a simple REST API that summarizes long text using Hugging Face's `facebook/bart-large-cnn` model.

---

## 🚀 Run Locally (Docker)

```bash
docker build -t summarizer-api -f docker/Dockerfile .
docker run -p 8000:8000 summarizer-api
```

Test:
```bash
curl -X POST "http://127.0.0.1:8000/summarize"      -H "Content-Type: application/json"      -d '{"text": "Your long input text here..."}'
```

---

## ☸️ Deploy to Kubernetes

Create namespace:
```bash
kubectl create ns ai-demo
```

Apply manifests:
```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl apply -f k8s/hpa.yaml
```

Check pods:
```bash
kubectl get pods -n ai-demo
```

Access service:
```bash
curl -X POST "http://<NODE_IP>:30080/summarize"      -H "Content-Type: application/json"      -d '{"text": "Some long article..."}'
```

---

## ✨ Features
- ✅ FastAPI for REST API  
- ✅ Hugging Face summarization model  
- ✅ Dockerized for portability  
- ✅ Kubernetes deployment with scaling  
- ✅ Horizontal Pod Autoscaler (HPA)  

---
