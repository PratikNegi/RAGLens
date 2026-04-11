# RAGLens
A RAG based model which gives insights, answer to incoming queries from provided audio/video with the help of local LLM.

## Step1
Convert the given audio to text chunks using AudioToChunks file. Then use modified_chunk for better embedding.

## Step2
Make the vector embedding of those chunks using chunk_embedding file and save it as joblib file.

## Step3
Now load the joblib file and take the user query and give it to prompt which will feed it to llm.  

