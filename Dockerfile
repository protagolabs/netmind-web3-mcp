FROM python:3.12-slim-trixie

# Pull Debian security updates at build time; the slim base also drops the
# imagemagick/openexr/libraw/unbound packages this service never uses.
RUN apt-get update \
    && apt-get upgrade -y --no-install-recommends \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace
COPY . .
# constraints.txt pins every dependency, so rebuilds are reproducible.
RUN pip install --no-cache-dir -c constraints.txt .
ENTRYPOINT ["netmind-web3-mcp"]
