import re
import tiktoken
tokenizer = tiktoken.get_encoding("gpt2")
with open ('the-verdict.txt', 'r', encoding='utf-8') as f:
    raw_text = f.read()


integers = tokenizer.encode(raw_text)
print(tokenizer.decode(integers))