FROM python:3.12-slim
WORKDIR /app
COPY kernel_kit/src/open_ring_kernel /app/open_ring_kernel
COPY mcpb/server/main.py /app/main.py
CMD ["python3", "/app/main.py"]
