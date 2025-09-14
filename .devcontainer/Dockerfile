FROM ubuntu:22.04

# step 1: install required packages
RUN apt-get update && apt-get install -y \
    git automake autoconf libtool pkg-config \
    build-essential python3-dev python3-pip curl \
    && rm -rf /var/lib/apt/lists/*

# step 2: install libpostal
RUN git clone https://github.com/openvenues/libpostal /usr/local/src/libpostal
WORKDIR /usr/local/src/libpostal
RUN ./bootstrap.sh && ./configure --datadir=/usr/local/share/libpostal && make -j$(nproc) && make install
RUN ldconfig

# step 3: install postal python bindings
RUN pip install postal


WORKDIR /app
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt


COPY . /app