FROM node:18-alpine

# Intentionally insecure demo container (do not use in production)
# ❌ Running as root
WORKDIR /app
COPY . .

# ❌ No lockfile pinning, installs whatever is latest at build time
RUN npm i

EXPOSE 3000
CMD ["node", "vulnerable.js"]
