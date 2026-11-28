FROM alpine:3.22
WORKDIR /app
COPY hello.sh /app/hello.sh
RUN chmod 0555 /app/hello.sh
USER nobody
CMD ["/app/hello.sh"]
