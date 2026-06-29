# Multi-stage Dockerfile for CivicVerse - Next.js + FastAPI Monorepo
# Optimized for Google Cloud Run deployment

# Multi-stage Dockerfile for CivicVerse - Next.js + FastAPI Monorepo
# Optimized for Google Cloud Run deployment

# Stage 1: Node.js build for Next.js frontend
FROM node:18-alpine AS frontend-builder

WORKDIR /app/frontend

# Copy frontend package files
COPY frontend/package.json frontend/package-lock.json ./

# Install all dependencies for build
RUN npm ci && npm cache clean --force

# Copy frontend source code
COPY frontend/ ./

# Build Next.js application
RUN npm run build

# Stage 2: Python environment setup
FROM python:3.12-slim AS python-builder

WORKDIR /app/backend

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Copy Python requirements
COPY backend/requirements.txt ./

# Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Stage 3: Final production image
FROM node:18-alpine

WORKDIR /app

# Install Python and runtime dependencies
RUN apk add --no-cache python3 py3-pip gcc musl-dev curl

# Copy Python dependencies from builder
COPY --from=python-builder /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages
COPY --from=python-builder /usr/local/bin /usr/local/bin

# Copy Python application code
COPY backend/api ./backend/api
COPY backend/requirements.txt ./backend/requirements.txt

# Copy Next.js build artifacts and frontend runtime files
COPY --from=frontend-builder /app/frontend/.next ./frontend/.next
COPY --from=frontend-builder /app/frontend/public ./frontend/public
COPY --from=frontend-builder /app/frontend/node_modules ./frontend/node_modules
COPY --from=frontend-builder /app/frontend/package.json ./frontend/package.json
COPY --from=frontend-builder /app/frontend/next.config.js ./frontend/next.config.js
COPY --from=frontend-builder /app/frontend/next-env.d.ts ./frontend/next-env.d.ts
COPY --from=frontend-builder /app/frontend/postcss.config.js ./frontend/postcss.config.js
COPY --from=frontend-builder /app/frontend/tailwind.config.ts ./frontend/tailwind.config.ts
COPY --from=frontend-builder /app/frontend/app ./frontend/app
COPY --from=frontend-builder /app/frontend/components ./frontend/components

# Set environment variables
ENV NODE_ENV=production
ENV PORT=8080
ENV PYTHONUNBUFFERED=1

# Create non-root user for security
RUN addgroup -g 1001 -S nodejs && \
    adduser -S nextjs -u 1001

# Change ownership
RUN chown -R nextjs:nodejs /app

# Switch to non-root user
USER nextjs

# Expose ports
EXPOSE 8080 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD curl -f http://localhost:8080/ || exit 1

# Start both Next.js and FastAPI servers in production
CMD ["sh", "-c", "cd frontend && npx concurrently \"next start -p 8080\" \"uvicorn ../backend/api/index.py:app --host 0.0.0.0 --port 8000\""]
