# Dependencies

from llama_index.embeddings.cohere import CohereEmbedding
from llama_index.core import VectorStoreIndex
from dotenv import load_dotenv
import os
from pinecone import Pinecone
from llama_index.vector_stores.pinecone import PineconeVectorStore
from llama_index.postprocessor.cohere_rerank import CohereRerank
# Loading the env variables
load_dotenv()

#Reranker
reranker = CohereRerank(api_key=os.getenv('cohere_api_key_1'), model='rerank-v4.0-fast', top_n=3)
# LLM config
#llm = Groq(model='qwen/qwen3-32b', api_key=os.getenv('GROQ_API_KEY_FREE_1'))

# Embedding Config
embed_model = CohereEmbedding(cohere_api_key=os.getenv('cohere_api_key_1'), model_name="embed-english-v3.0")

# Pinecone
INDEX_NAME = 'neva-tech-cohere-policy-1'
pc = Pinecone(os.getenv('Second-api-key'))



pc_index = pc.Index(INDEX_NAME)
pc_vector_store = PineconeVectorStore(pinecone_index=pc_index)

# Query Engine
my_index = VectorStoreIndex.from_vector_store(vector_store=pc_vector_store,embed_model=embed_model)
#chat_engine = index.as_chat_engine(llm=llm)


