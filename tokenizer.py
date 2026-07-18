import matplotlib.pyplot as plt
import pandas as pd
import tiktoken

text = """
Artificial Intelligence (AI) is transforming software engineering by enabling 
AI-native development, automated code generation, 
and intelligent software testing.
"""
print (text)

encoding = tiktoken.get_encoding("cl100k_base")
tokens = encoding.encode(text)
print(f"Number of tokens: {len(tokens)}")
print(f"Tokens: {tokens}")

decoded= [encoding.decode([token]) for token in tokens]
print(f"Decoded: {decoded}")

df = pd.DataFrame({'Token': tokens, 'Decoded': decoded})
df.to_csv('tokens.csv', index=False)

input_tokens=len(tokens)
output_tokens=300
gpt41_input_price =2.00 
gpt41_output_price =8.00 
cost = ((input_tokens/1_000_000)*gpt41_input_price)+((output_tokens/1_000_000)*gpt41_output_price)
print(f"EstimatedCost(USD):${cost}")

usd_to_inr=95 
cost_inr=cost*usd_to_inr 
print(f"EstimatedCost(INR):${cost_inr:.5f}")

prompt1="""
        Explain Deep Learning. # creates a variable named prompt1 to store the first prompt.
        """
prompt2= """            #Creates another variable named prompt2. 
            Explain Deep Learning in details with mathematical derivations, historical development, real-world applications, advantages, future scope, code examples, research papers, and references.
"""

tokens1=len(encoding.encode(prompt1))
tokens2=len(encoding.encode(prompt2))
print(tokens1,tokens2)

plt.figure(figsize=(6,4)) 
plt.bar(["Short Prompt", "long Prompt"],[tokens1,tokens2]) 
plt.ylabel("Number of Tokens") 
plt.show()


