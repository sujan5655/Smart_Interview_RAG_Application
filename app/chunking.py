def fixed_chunking(text:str,chunk_size:int=500,overlap:int=100)->list[str]:
  chunks=[]
  start=0
  while start<len(text):
    end=start+chunk_size
    chunk=text[start:end].strip()
    if chunk:
      chunks.append(chunk)
    start+=chunk_size-overlap
    return chunks

def recursive_chunking(
    text:str,
    chunk_size:int=500,
)->list[str]:
  seperators=["\n\n","\n",". "," "]
  chunks=[]
  remaining=text
  while len(remaining)>chunk_size:
    split_position=-1
    for separator in seperators:
      position = remaining.rfind(separator, 0, chunk_size)
      if position != -1:
                split_position = position
                break
    if split_position == -1:
            split_position = chunk_size
    chunk = remaining[:split_position].strip()

    if chunk:
            chunks.append(chunk)

    remaining = remaining[split_position:].strip()
  if remaining:
        chunks.append(remaining)

  return chunks
