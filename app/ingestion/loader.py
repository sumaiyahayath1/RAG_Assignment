from langchain_community.document_loaders import TextLoader

def load_document(path):
    loader = TextLoader(path)
    return loader.load()