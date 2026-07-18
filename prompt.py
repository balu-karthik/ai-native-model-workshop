import tiktoken

encoding= tiktoken.get_encoding("cl100k_base")

prompt_old="Write a detailed explanation of Artificial Intelligence with adequate examples."
prompt_new="Explain AI in 5 sentences."
old_tokens=len(encoding.encode(prompt_old))
new_tokens=len(encoding.encode(prompt_new))
print("Original",old_tokens,"Compressed",new_tokens)
print("Saved",old_tokens-new_tokens)

percentage_saved=((old_tokens-new_tokens)/old_tokens)*100
print(f"Percentage of tokens saved: {percentage_saved:.2f}%")