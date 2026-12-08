FROM python:3.12-slim
WORKDIR /app
COPY reviewbench reviewbench
COPY tests tests
COPY examples examples
RUN useradd --create-home reviewer
USER reviewer
CMD ["python", "-m", "unittest", "discover", "-s", "tests", "-v"]
