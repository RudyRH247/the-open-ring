FROM python:3.12-slim
WORKDIR /app
COPY mcp_server/ /app/mcp_server/
CMD ["python3", "/app/mcp_server/server.py"]
