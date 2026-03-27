

def on_received_number(receivedNumber):
    basic.show_number(H)
radio.on_received_number(on_received_number)

def on_button_pressed_a():
    global
    helpers= 67 * 9
    H =10
    H = H + 1
    radio.send_number(H)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_received_string(receivedString):
    basic.show_string("" + str((H)))
radio.on_received_string(on_received_string)

def on_button_pressed_b():
    global H
    H = len("GO HAWKS")
    radio.send_number(H)
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_logo_pressed():
    radio.send_string("IOWA WINS!!")
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)
