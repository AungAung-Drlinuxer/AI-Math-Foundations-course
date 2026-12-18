# Build context: repository root (docker build -f web/Dockerfile .)
FROM node:24-alpine AS build
WORKDIR /repo

# Install dependencies first so layer is cached across content changes.
COPY web/package.json web/package-lock.json ./web/
RUN cd web && npm ci --no-audit --no-fund

# Content sources needed by scripts/sync-content.mjs (multi-course layout)
COPY courses ./courses
COPY web ./web

# Pyodide runtime for the in-browser Python labs (/pyodide/). It is gitignored and
# excluded from the build context (13 MB), so copy it out of the npm package here —
# without it every lab and drill fails with "Pyodide script load failed".
RUN mkdir -p web/public/pyodide && cp -r web/node_modules/pyodide/. web/public/pyodide/ && \
    rm -f web/public/pyodide/console*.html web/public/pyodide/*.map web/public/pyodide/*.d.ts

RUN cd web && npm run build

FROM nginx:1.27-alpine
# nginx mime.types: application/wasm (Pyodide streaming); font types are set in nginx.conf
RUN grep -q 'application/wasm' /etc/nginx/mime.types || \
        sed -i 's|application/octet-stream bin;|application/octet-stream bin;\n    application/wasm wasm;|' /etc/nginx/mime.types
COPY web/nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /repo/web/out /usr/share/nginx/html
EXPOSE 80
