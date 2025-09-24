#!/bin/bash
docker run --rm -v $PWD:/home/user/app -w /home/user/app buildozer-local buildozer android debug
