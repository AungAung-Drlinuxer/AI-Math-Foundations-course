# Build context: repository root (docker build -f web/Dockerfile .)
FROM node:24-alpine AS build
WORKDIR /repo

# Install dependencies first so layer is cached across content changes.
COPY web/package.json web/package-lock.json ./web/
RUN cd web && npm ci --no-audit --no-fund

# Content sources needed by scripts/sync-content.mjs
COPY README.md COURSE_OUTLINE.md GLOSSARY.md ./
COPY modules ./modules
COPY images ./images
COPY web ./web

RUN cd web && npm run build

FROM nginx:1.27-alpine
# nginx mime.types: application/wasm (Pyodide streaming); font types are set in nginx.conf
RUN grep -q 'application/wasm' /etc/nginx/mime.types || \
        sed -i 's|application/octet-stream bin;|application/octet-stream bin;\n    application/wasm wasm;|' /etc/nginx/mime.types
COPY web/nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /repo/web/out /usr/share/nginx/html
EXPOSE 80
