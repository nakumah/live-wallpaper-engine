# Live Wallpaper Engine


Why did I build this... ? 
- I wanted to learn and practice OpenGL
- I wanted my wallpaper to react based on my inputs to the computer

This wallpaper reacts based on keys type and ambient sound gotten from the microphone.

There's some keylogging code, but I couldn't get the database to work on multiple threads
and couldn't be bothered to make it work.
The idea behind storing the keys typed was to have like a playback feature during idle times
but his may prove to be a security risk??? yes.

Actually setting it to be a wallpaper for windows required extra ctype configurations
man's lazy. The goal was opengl and I am fine with that.

Does this have any practical applications, like it is useful to the user, not really.
Just for funsies

## Usage
- Clone repository
- create virtual environment
- install requirements
- run python file
- tada !!!


Uncomment the camera interactions piece of code if you want to move in space