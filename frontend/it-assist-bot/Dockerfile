FROM node:18-alpine AS build
WORKDIR /app

# Install dependencies and build
COPY frontend/it-assist-bot/package.json frontend/it-assist-bot/package-lock.json* ./
COPY frontend/it-assist-bot/ ./
RUN npm ci
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
