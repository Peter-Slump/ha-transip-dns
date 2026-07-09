ARG BUILD_FROM=ghcr.io/home-assistant/base:3.23
FROM ${BUILD_FROM}

RUN apk add --no-cache python3 py3-pip py3-virtualenv

COPY requirements.txt /tmp/
RUN python3 -m venv /opt/venv \
    && /opt/venv/bin/pip install --no-cache-dir -r /tmp/requirements.txt

COPY transip_dns.py /app/
COPY run.sh /
RUN chmod a+x /run.sh

ENV PATH="/opt/venv/bin:$PATH"

WORKDIR /data
CMD ["/run.sh"]
