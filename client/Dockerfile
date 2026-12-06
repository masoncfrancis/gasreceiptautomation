FROM node:26-alpine AS builder

WORKDIR /app

COPY package*.json .

RUN npm ci

COPY . .

ARG VITE_OIDC_ISSUER
ARG VITE_OIDC_CLIENT_ID
ARG VITE_OIDC_AUDIENCE
ARG VITE_OIDC_REDIRECT_URI

RUN npm run build

FROM nginx:alpine

COPY nginx.conf /etc/nginx/conf.d/default.conf

COPY --from=builder /app/dist /usr/share/nginx/html

EXPOSE 8003

CMD ["nginx", "-g", "daemon off;"]
