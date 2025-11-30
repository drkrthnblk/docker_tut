# FROM python:alpine
FROM alpine:latest

# Set a working directory inside the container
WORKDIR /app

# Copy application files into the container
COPY . /app

# if using alpine, need to install python
RUN apk add --no-cache python3

# run single command in exec form
# CMD ["python3", "hello.py"]

# run multiple runtime commands via a shell
# CMD ["sh", "-c", "python3 hello.py && echo 'finished'"]

# run multiple runtime commands via a shell script
CMD ["sh", "start.sh"]