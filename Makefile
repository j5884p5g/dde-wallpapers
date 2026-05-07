all:build clean

build:
	sh debian/pwn.sh || true
	./blur_image.sh

clean:
	rm -rf image-blur
