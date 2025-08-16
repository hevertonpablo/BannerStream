FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Debug: listar pacotes instalados para garantir que moviepy está presente
RUN pip list

COPY . .


RUN apt-get update && apt-get install -y \
	wget \
	unzip \
	fonts-liberation \
	libnss3 \
	libxi6 \
	libxcursor1 \
	libxss1 \
	libxcomposite1 \
	libasound2 \
	libxtst6 \
	libatk1.0-0 \
	libgtk-3-0 \
	chromium-driver

ENV CHROME_BIN=/usr/bin/chromium
ENV CHROMEDRIVER_PATH=/usr/bin/chromedriver

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
