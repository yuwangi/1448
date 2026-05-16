FROM nginx:alpine

# Copy static frontend files to nginx
COPY index.html /usr/share/nginx/html/index.html

# Expose port (Frontend port defined in rules 31448)
EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
