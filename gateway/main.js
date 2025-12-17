import { ApolloServer } from 'apollo-server';
import { ApolloGateway, IntrospectAndCompose } from '@apollo/gateway';

const gateway = new ApolloGateway({
  supergraphSdl: new IntrospectAndCompose({
    subgraphs: [
      { name: "userservice", url: "http://localhost:8000/graphql" },
      { name: "productservice", url: "http://localhost:8001/graphql" },
    ],
  }),
});

const server = new ApolloServer({
  gateway,
  subscriptions: false, 
});

server.listen().then(({ url }) => {
  console.log(`Apollo Federation Gateway is running at ${url}`);
}).catch(err => {
  console.error('Failed to start Apollo Gateway:', err);
});
