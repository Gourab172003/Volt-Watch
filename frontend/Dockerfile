FROM node:20-alpine

WORKDIR /app
COPY package.json /app/package.json
RUN npm install

COPY . /app

# reinstall after full copy to ensure vite exists even with bind mounts
RUN npm install

EXPOSE 5173
CMD ["npm", "run", "dev"]