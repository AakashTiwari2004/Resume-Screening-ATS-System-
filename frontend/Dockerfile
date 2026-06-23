FROM node:18-slim AS build
WORKDIR /app
COPY package.json package-lock.json* ./
# Use npm ci when lockfile exists for reproducible builds, otherwise fall back with legacy-peer-deps
RUN npm install --legacy-peer-deps --loglevel=info
COPY . /app
RUN npm run build

FROM node:18-slim AS runner
WORKDIR /app
RUN npm install -g serve
COPY --from=build /app/dist ./dist
EXPOSE 3000
CMD ["serve", "-s", "dist", "-l", "3000"]
