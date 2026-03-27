let H = 0
radio.onReceivedNumber(function (receivedNumber) {
    basic.showNumber(H)
})
input.onButtonPressed(Button.A, function () {
    H = 67 * 9
    H = H / 10
    H = H + 1
    radio.sendNumber(H)
})
radio.onReceivedString(function (receivedString) {
    basic.showString("" + (H))
})
input.onButtonPressed(Button.B, function () {
    H = "GO HAWKS".length
    radio.sendNumber(H)
})
input.onLogoEvent(TouchButtonEvent.Pressed, function () {
    radio.sendString("IOWA WINS!!")
})
