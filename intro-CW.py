import os

def hidden(message1="hello gurl"):#put a message in case the user did not input one

    magic_header="pass" #This is the signature added for the message

    photo=input("Please enter the image path only BMP format and no quotes: ").strip()


    try:
        with open(photo,"rb") as file:
            data = bytearray(file.read())
            print("Image size is :", os.path.getsize(photo),"bytes")
             
    except FileNotFoundError:
         print("Couldn't find the file. Issue could be with the path.")
         return
    except OSError:
         print("Unable to read the file. Issue could be with file check if it is the correct format")
         return
    except Exception:
         print("Unkown error occured.")
         return
#Here I opened the file using the path given then read it as a bytearray and checked the image size

    message=input("Please enter the message perfered: ")
    start=54 # Skipped header
    mess_index=0
    message_bits=""

    #Asked for message and skipped the header as not to mess with the image file

    image_bytes=len(data)-start # Here I am calculating the number of bytes available
    #Here I am calculating the number of bytes needed to hide the message plus a header character
    reserved_bits=(len(magic_header)*8) + 8 + 64 + 32
    max_len=(image_bytes - reserved_bits)
    
    if len(message)*8 >max_len:
        print("message is too long please enter a shorter message the maxx len is : ", max_len)
        return
    
    for char in message:
        bin_char = format(ord(char), '08b')
        message_bits+= bin_char
    message_bits += "00000000"
    # Here I am converting the message into binary and adding a null character at the end to signify the end of the message

   

    magic_bits="".join(format(ord(m_char), '08b') for m_char in magic_header)
    final_bits=magic_bits + message_bits #Here I added the magic header to the message bits
    final_bits_len=len(final_bits)


    width=int.from_bytes(data[18:22], byteorder="little")
    height=int.from_bytes(data[22:26], byteorder="little")

    width_bits=format(width,'032b')
    height_bits=format(height,'032b')
    dimension_bits=width_bits + height_bits

        

    for i, bit in enumerate(final_bits):
        data[start+ i]= data[start+ i] & 0b11111110 | int(bit)
        #Here I modified the LSB of each byte to hide the message


    dimension_start= start + len(final_bits)
    for i, bit in enumerate(dimension_bits):
        data[dimension_start + i]= data[dimension_start + i] & 0b11111110 | int (bit)


    
    length_bits= format(final_bits_len,'032b')
    for i, bit in enumerate(length_bits):
        data[start-32+i]= (data[start-32+i]& 0b11111110 | int(bit))

    try:
        output=photo.replace(".bmp","_hidden.bmp")
        with open(output,"wb") as file:
            file.write(data)
            print("Message hidden in ", output)
    except Exception:
        print("Unkown error has occured.")

    #Here I am handling the ouput file and writing the modified data to a new file
        
hidden()

chnage="change"



















def decode():

    magic_header2="pass"

    photo2=input("Please enter the photo path only BMP format and no quotes: ").strip()
    try:
        with open(photo2,"rb") as file:
            data = bytearray(file.read())
            print("Image size is :", os.path.getsize(photo2),"bytes")
             
    except FileNotFoundError:
        print("Couldn't find the file. Issue could be with the path.")
        return
    except OSError:
        print("Unable to read the file. Issue could be with file check if it is the correct format")
        return
    except Exception:
        print("Unkown error occured.")
        return
    #Same thing opened file and checked size

    start_decode=54

    length_bits_decode=''.join(str(data[start_decode -32 + i] & 1 ) for i in range(32))
    final_bits_len_decode=int(length_bits_decode,2)


    if final_bits_len_decode <= 0 or final_bits_len_decode> (len(data)-start_decode):
        print("No Hidden message found")
        return
    #checking if image has a message

    final_bits_decode=''.join( str(data[start_decode+i] & 1) for i in range(final_bits_len_decode) )

    magic_len= len(magic_header2) *8
    preview_bits= final_bits_decode[:len(magic_header2)*8]
    preview=""
    for i in range(0,len(preview_bits),8):
        if len(preview_bits[i:i+8])==8:

            preview+=chr(int(preview_bits[i:i+8],2))

    if not preview.startswith(magic_header2):
        print("Image has no hiden message found")
        return


    message=""

    for i in range(0,len(final_bits_decode),8):
        bytes_message = final_bits_decode[i:i+8]
        if bytes_message =="00000000":
            break
        try:
            message+= chr(int(bytes_message,2))
        except ValueError:
            print("Incorrect value")
        except Exception:
            print("Unkown error")
    #Here I am converting the binary back to characters
    
    
    message3=message[len(magic_header2) : ]
    #Here I am removing the magic header from the message if it exists


    dimension_start_decode= start_decode + final_bits_len_decode
    dimension_bits_decode= ''.join(str(data[dimension_start_decode+i] & 1) for i in range(64))


    stored_width=int(dimension_bits_decode[:32], 2)
    stored_height=int(dimension_bits_decode[32:], 2)

    current_width= int.from_bytes(data[18:22], byteorder="little")
    current_height= int.from_bytes(data[22:26], byteorder="little")

    if stored_width!= current_width or stored_height != current_height:
        print("Image has been tampered with.")



    print("Hidden message is: ", message3)

decode()

