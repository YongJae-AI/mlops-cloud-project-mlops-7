<<<<<<< HEAD
# weather-mlops/Dockerfile
FROM python:3.11-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    TZ=Asia/Seoul \
    PIP_NO_CACHE_DIR=1

# OS 필수 패키지
RUN apt-get update && apt-get install -y --no-install-recommends \
      build-essential gcc tzdata curl \
=======
# 운영용 Dockerfile
FROM python:3.11-bookworm

# 환경 변수 설정
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    TZ=Asia/Seoul \
    PIP_NO_CACHE_DIR=1 \
    PYTHONPATH=/app/src

# 시스템 패키지 설치
RUN apt-get update && apt-get install -y --no-install-recommends \
      build-essential gcc tzdata curl \
      fonts-noto-cjk fonts-noto-cjk-extra \
>>>>>>> main
 && ln -snf /usr/share/zoneinfo/$TZ /etc/localtime \
 && echo $TZ > /etc/timezone \
 && rm -rf /var/lib/apt/lists/*

<<<<<<< HEAD
WORKDIR /app

# 1) requirements만 먼저 복사 → 의존성 캐시
=======
# 작업 디렉토리 설정
WORKDIR /app

# 의존성 파일 복사 및 설치
>>>>>>> main
COPY requirements.txt .
RUN python -m pip install --upgrade pip && \
    pip install -r requirements.txt

<<<<<<< HEAD
# 2) 애플리케이션 소스/설정 복사 (merge된 코드가 들어감)
COPY src/ src/
COPY conf/ conf/
COPY .env.example .env.example
COPY README.md .

# 비루트 실행(보안)
RUN useradd -m appuser
USER appuser

# 기본 실행: FastAPI 서버 (필요 시 docker run에서 명령으로 override 가능)
EXPOSE 8000
CMD ["python", "-m", "uvicorn", "src.serving.app:app", "--host", "0.0.0.0", "--port", "8000"]

=======
# 애플리케이션 소스 코드 복사
COPY src/ ./src/

# 필요한 디렉토리 생성
RUN mkdir -p data logs models experiments

# 비root 사용자 생성 (보안)
RUN groupadd -r mlops && useradd -r -g mlops mlops
RUN chown -R mlops:mlops /app
USER mlops

# 헬스체크
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import sys; sys.exit(0)"

# 기본 명령어 (유연하게 오버라이드 가능)
CMD ["python", "-c", "print('MLOps Container Ready')"]
>>>>>>> main
