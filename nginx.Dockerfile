FROM nginx:alpine
# Delete the default configuration
RUN rm /etc/nginx/conf.d/default.conf
# Copy the reverse proxy configuration
COPY reverse-proxy.conf /etc/nginx/nginx.conf
EXPOSE 80