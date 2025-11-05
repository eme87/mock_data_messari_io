FROM python:3.10-slim

WORKDIR /usr/src/app

RUN pip install Flask

COPY ./mock.messari.api/mock_messari.py .

EXPOSE 5000

CMD ["python", "./mock_messari.py"]