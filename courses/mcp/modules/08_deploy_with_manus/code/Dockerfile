# Bookfinder MCP server — container image for remote deploy.
# Build:  docker build -t bookfinder-mcp .
# Run:    docker run -p 3908:3908 bookfinder-mcp
# In production, put an HTTPS reverse proxy (or platform TLS) in front of port 3908.
FROM node:26-slim
WORKDIR /app
COPY package.json ./
RUN npm install --omit=dev
COPY tsconfig.json ./
COPY src ./src
ENV PORT=3908
EXPOSE 3908
CMD ["npx", "tsx", "src/http_server.ts"]
