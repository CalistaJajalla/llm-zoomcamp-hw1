from dotenv import load_dotenv
load_dotenv()
 
from openai import OpenAI
from gitsource import GithubRepositoryDataReader, chunk_documents
from minsearch import Index
from rag_helper import RAGBase
import json
 
openai_client = OpenAI()
 
# Preparation
print('Fetching lesson pages...')
reader = GithubRepositoryDataReader(
    repo_owner='DataTalksClub',
    repo_name='llm-zoomcamp',
    commit_id='8c1834d',
    allowed_extensions={'md'},
    filename_filter=lambda path: '/lessons/' in path,
)
files = reader.read()
documents = [f.parse() for f in files]
 
# Q1 
print(f'Q1: {len(documents)} lesson pages')
 
# Q2
index = Index(text_fields=['content'], keyword_fields=['filename'])
index.fit(documents)
QUERY = 'How does the agentic loop keep calling the model until it stops?'
results = index.search(QUERY, num_results=5)
print(f'Q2: {results[0]["filename"]}')
 
# Q3
assistant = RAGBase(index=index, llm_client=openai_client)
answer, usage = assistant.rag(QUERY)
print(f'Q3: {usage.input_tokens} input tokens')
 
# Q4
chunks = chunk_documents(documents, size=2000, step=1000)
print(f'Q4: {len(chunks)} chunks')
 
# Q5
chunk_index = Index(text_fields=['content'], keyword_fields=['filename'])
chunk_index.fit(chunks)
chunk_assistant = RAGBase(index=chunk_index, llm_client=openai_client)
answer2, usage2 = chunk_assistant.rag(QUERY)
ratio = usage.input_tokens / usage2.input_tokens
print(f'Q5: {usage2.input_tokens} tokens (chunked) vs {usage.input_tokens} (full) = {ratio:.1f}x fewer')
 
# Q6
def search(query: str) -> list:
    """Search the course lessons for content matching the given query."""
    return chunk_index.search(query, num_results=5)
 
search_tool = {
    'type': 'function', 'name': 'search',
    'description': 'Search the course lessons for content matching the given query.',
    'parameters': {
        'type': 'object',
        'properties': {'query': {'type': 'string', 'description': 'Search query.'}},
        'required': ['query'], 'additionalProperties': False
    }
}
 
AGENT_INSTRUCTIONS = (
    'You are a course teaching assistant. Answer the student question using the '
    'search tool. Make multiple searches with different keywords before answering.'
)
AGENT_Q = 'How does the agentic loop work, and how is it different from plain RAG?'
 
messages = [
    {'role': 'developer', 'content': AGENT_INSTRUCTIONS},
    {'role': 'user', 'content': AGENT_Q},
]
 
def make_call(call):
    args = json.loads(call.arguments)
    result = search(**args)
    return {'type': 'function_call_output',
            'call_id': call.call_id,
            'output': json.dumps(result, indent=2)}
 
count = 0
while True:
    has_calls = False
    response = openai_client.responses.create(
        model='gpt-5.4-mini', input=messages, tools=[search_tool]
    )
    messages.extend(response.output)
    for item in response.output:
        if item.type == 'function_call':
            messages.append(make_call(item))
            has_calls = True
            count += 1
    if not has_calls:
        break
 
print(f'Q6: search called {count} times')
 
# Summary 
print('\n=== ANSWERS ===')
print(f'Q1: {len(documents)}')
print(f'Q2: {results[0]["filename"]}')
print(f'Q3: {usage.input_tokens}')
print(f'Q4: {len(chunks)}')
print(f'Q5: {ratio:.1f}x fewer')
print(f'Q6: {count}')
