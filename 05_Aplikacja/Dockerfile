FROM python:3.13.18-slim-trixie@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7
ENV PYTHONDONTWRITEBYTECODE=1 HOME=/tmp OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
    PYTHONPATH=/demo:/dane/03_Problemy_biznesowe
WORKDIR /demo
COPY requirements.lock /tmp/
RUN python -m pip install --no-cache-dir --disable-pip-version-check --require-hashes --only-binary=:all: -r /tmp/requirements.lock && python -m pip check
USER 1000:1000
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]
