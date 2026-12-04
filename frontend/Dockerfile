# Static frontend: the Lesson 1 lesson-player prototype, served by nginx.
# No build step — index.html is the served entry point.
FROM nginx:alpine
COPY . /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
