FROM golang:1.25-alpine AS builder
WORKDIR /src
COPY go.mod go.sum ./
RUN go mod download
COPY . .
RUN CGO_ENABLED=0 go build -o /out/server .

FROM alpine:3.22
RUN adduser -D appuser
COPY --from=builder /out/server /usr/local/bin/server
USER appuser
ENV LOG_LEVEL=info
EXPOSE 8080
ENTRYPOINT ["server"]
CMD ["--port", "8080"]
