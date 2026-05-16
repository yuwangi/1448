FROM python:3.11-slim

WORKDIR /app

# Set registry for pip if needed, but standard is usually fine. 
# Using mirrors to speed up build inside China if environment allows.
# RUN pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Match the port in main.py
EXPOSE 8448

CMD ["python", "main.py"]
