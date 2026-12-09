def binary_addition(a,b):
  max_len =max(len(a),len(b))
  a=a.zfill(max_len)
  b=b.zfill(max_len)
  result =''
  carry =0
  for i in range(max_len-1,-1,-1):
    total =carry+int(a[i])+int(b[i])
    result=str(total%2)+result
    carry =total//2
  if carry:
    result ='1'+result
  if len(result)>max_len:
    result =binary_addition(result[1:],result[0])
  return result[-max_len:]
def ones_complement(binary_str):
  return ''.join('1' if b=='0' else '0' for b in binary_str)
def calculate_checksum(data_blocks):
  checksum =data_blocks[0]
  for block in data_blocks[1:]:
    checksum =binary_addition(checksum,block)
  checksum =ones_complement(checksum)
  return checksum
def verify_checksum(data_blocks,received_checksum):
  total=data_blocks[0]
  for block in data_blocks[1:]:
    total =binary_addition(total,block)
  total =binary_addition(total,received_checksum)
  return all(bit=='1' for bit in total)
if __name__=='__main__':
  sender_data =["11010101","10101010","11110000"]
  print("------- SENDER SIDE-------")
  print("sender data blocks:")
  for block in sender_data:
    print(block)
  checksum =calculate_checksum(sender_data)
  print("sender checksum:",checksum)
  print("\n -------RECEIVER SIDE-------")
  print("enter the received data blocks:")
  received_data =[]
  for i in range(len(sender_data)):
    block=input(f"block{i+1}:")
    received_data.append(block)
  received_checksum =input("enter the received checksum:")
  print("\n checking...")
  if verify_checksum(received_data,received_checksum):
    print("data is correct")
  else:
    print("data is incorrect")