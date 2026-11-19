# Cel: powtarzalne środowisko demonstracji. Przykład: docker build -t taskcli .
# Wybierz odpowiednią wersję bazową, dla produkcji stosuj świadomą strategię pinowania.
FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PYTHONUTF8=1
WORKDIR /app
RUN useradd --create-home --uid 10001 appuser
COPY src/ /app/src/
COPY tests/ /app/tests/
USER appuser
ENTRYPOINT ["python", "-m", "src.app"]
CMD ["Przykładowe zadanie"]
