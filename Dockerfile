FROM node:22

WORKDIR /testdocker

COPY . .

EXPOSE 5173

RUN npm install

CMD [ "npm", "run", "dev" ]