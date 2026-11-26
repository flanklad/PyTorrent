
def identify_type(data):
    if not data:
        raise ValueError("Empty bencode data")

    if data.startswith(b'i'):
        return "integer"

    elif data.startswith(b'l'):
        return "list"

    elif data.startswith(b'd'):
        return "dictionary"

    elif data[0:1].isdigit():
        return "string"

    else:
        raise ValueError("Invalid bencode data")

def decode_integer(data,position):
    end=data.find(b'e',position)

    if end==-1:
        raise ValueError("Invalid integer terminator")

    number_data=data[position+1:end]

    if number_data==b'-0':
        raise ValueError("Negative zero is invalid")

    if number_data.startswith(b"0") and len(number_data)>1:
        raise ValueError("Leading zeroes not valid")

    if number_data.startswith(b"-0"):
        raise ValueError("Negative Leading zeroes are invalid")

    digits=number_data[1:] if number_data.startswith(b"-") else number_data

    if not digits.isdigit():
        raise ValueError("Invalid integer")

    if not number_data:
        raise ValueError("Empty Integer")
    number= int(number_data)
    return number,end+1
    """
    b'i42e' -> 42
b'i100e' -> 100
b'i-25e' -> -25
"""

def decode_string(data,position):
    separator= data.find(b':',position)#finds from the current position provided

    if separator==-1:
        raise ValueError("Missing string length separator :")

    length_data=data[position:separator]

    if len(length_data)>1 and length_data.startswith(b"0"):
        raise ValueError("Leading zeroes in string length")
    #This allows 0: (an empty string), but rejects 03:cat.

    if not length_data or not length_data.isdigit():
        raise ValueError("Invalid string length")

    length=int(length_data)

    start= separator+1
    end= start+length

    if end > len(data):
        raise ValueError("String length exceeds available data")

    return data[start:end],end

def decode_list(data,position):#recursive
    """
     A list can contain another list
     We will use recursion for this complex nesting of lists
    """
    result=[]

    position+=1

    while data[position:position+1]!=b'e':
        value,position=decode(data,position)
        result.append(value)

    position+=1

    return result,position

def decode_dictionary(data,position):
    result= {}

    position+=1

    previous_key =None
    while data[position:position + 1] != b'e':
        print("Dictionary position:", position)

        key, position = decode(data, position)
        print("Decoded key:", key, "Next position:", position)

        value, position = decode(data, position)
        print("Decoded value:", value, "Next position:", position)

        result[key] = value

        if not isinstance(key,bytes):
            raise ValueError("Dictionary keys must be byte string")

        if previous_key is not None and previous_key>= key:
            raise ValueError("Dictionary keys must be Sorted")

        previous_key = key

    position+=1
    return result,position

def decode(data,position=0):
    if position>= len(data):
        raise ValueError("Unexpected end of bencode data")

    current=data[position:position+1]#one at a time

    print("Position:", position)
    print("Current byte:", current)

    if current==b'i':
        return decode_integer(data,position)

    elif current==b'l':
        return decode_list(data,position)

    elif current == b'd':
        return decode_dictionary(data, position)

    elif current.isdigit():
        return decode_string(data, position)

    else:
        raise ValueError("Invalid bencode data")

"""
decode()
   |
   |-- decode_integer()
   |
   |-- decode_string()
   |
   |-- decode_list()
   |       |
   |       └── decode()  (recursive)
   |
   └── decode_dictionary()
           |
           └── decode()  (recursive)
           
           """
data = b"d4:infod4:name4:testee"

value, next_position = decode(data)

print(value)
print(next_position)

