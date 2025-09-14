FROM ubuntu:22.04

# krok 1: narzędzia budujące
RUN apt-get update && apt-get install -y \
    git automake autoconf libtool pkg-config \
    build-essential python3-dev python3-pip curl \
    && rm -rf /var/lib/apt/lists/*

# krok 2: pobranie i budowa libpostal
RUN git clone https://github.com/openvenues/libpostal /usr/local/src/libpostal
WORKDIR /usr/local/src/libpostal
RUN ./bootstrap.sh && ./configure --datadir=/usr/local/share/libpostal && make -j$(nproc) && make install
RUN ldconfig

# krok 3: instalacja bindingów pythonowych
RUN pip install postal