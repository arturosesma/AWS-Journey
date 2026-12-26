FROM nginx:alpine AS travel

WORKDIR /usr/share/nginx/html

COPY index.html ./

EXPOSE 80

LABEL version="1.0"

# The image TAG is not written here. You give it when you build:
#   docker build -t toy-travel:1.0 .
#                   name      :tag