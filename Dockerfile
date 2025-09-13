FROM ubuntu:20.04

RUN apt-get update -y --fix-missing
RUN apt-get install -y python3-pip python3-dev
RUN apt-get install bridge-utils
RUN apt install git zip -y && pip3 install boto3
RUN apt install -y build-essential libssl-dev libffi-dev python3-dev
RUN apt-get update && apt-get install -y whatweb

# RUN pip3 install whatweb
RUN git clone https://github.com/urbanadventurer/WhatWeb.git


COPY main.py ./
CMD [ "python3", "main.py"]