FROM python:3.12-slim
WORKDIR /app
COPY stdio.py .
ENV READYAPIS_API_KEY=""
CMD ["python3", "stdio.py"]
