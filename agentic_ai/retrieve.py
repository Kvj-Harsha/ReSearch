from pinecone.grpc import PineconeGRPC as Pinecone

# Initialize Pinecone client
api_key = "pcsk_3qw2BZ_HbUC2vELMMq549rYX2o8b5BbfwQ8xSjvDnbNB7AG3GRPtS8CEd8qdDLPwN2CcrQ"
pc = Pinecone(api_key=api_key)

# Connect to your index
index_host = "quickstart-py-02vwk3u.svc.aped-4627-b74a.pinecone.io"
index = pc.Index(host=index_host)

# List all known vector IDs (replace with your actual IDs)
vector_ids = ["document1#first", "document1#second"]  # Add all your vector IDs here

# Fetch vectors from the namespace
all_vectors = index.fetch(ids=vector_ids, namespace="example-namespace")

# Print each vector with its metadata
for vid, vec in all_vectors.vectors.items():
    print("ID:", vid)
    print("Vector Values (first 10 dims):", vec.values[:1000], "...")  # first 10 dims for readability
    print("Vector Dimension:", len(vec.values))
    print("Metadata:", vec.metadata)
    print("="*50)
