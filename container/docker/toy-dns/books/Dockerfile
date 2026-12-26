FROM nginx:alpine AS books

# The folder where Nginx looks for web pages
WORKDIR /usr/share/nginx/html

# "." means the current folder (the WORKDIR above)
COPY index.html ./

EXPOSE 80

LABEL version="1.0"