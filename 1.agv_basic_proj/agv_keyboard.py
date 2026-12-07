import curses
from Donkibot_i import Comm
from Donkibot_i import detect_serial_port

def main(stdscr):
    port = detect_serial_port()

    if port is None:
        print("No serial port detected. Exiting.")
        exit()
    try:
        agv = Comm(port=port, baudrate=115200)
    except Exception as e:
        print(f"Failed to start program: {e}")
        exit()
            
    baudrate = 115200
    # agv = Comm(port, baudrate)  # This line is redundant since agv is already initialized above
    #curses initialization
    curses.curs_set(0)   # hide cursor
    stdscr.clear()
    stdscr.addstr(0,0,"Move the robot.(stop 'q')\n\r")

    while True:
        key = stdscr.getch()   # Gain a word
        
        if key == ord('q') or key == ord('Q'):
            print("Exiting...", end='\n\r')
            break
      
        elif key == curses.KEY_UP:
            print("Moving Forward", end='\n\r')
            agv.CLR(200,200)

        elif key == curses.KEY_DOWN:
            print("Moving Backward", end='\n\r')
            agv.CLR(-200,-200)
          
        elif key == curses.KEY_LEFT:
            print("Steering Left", end='\n\r')
            agv.CLR(-50,200)

        elif key == curses.KEY_RIGHT:
            print("Steering Right", end='\n\r')
            agv.CLR(200,-50)

        elif key == ord('r'):  # pivot left
            print("Pivoting Left", end= '\n\r')
            agv.CLR(0,200)

        elif key == ord('t'):  # pivot right
            print("Pivoting Right", end= '\n\r')
            agv.CLR(200,0)


        elif key == 48:     # ascii code 48 == '0'
            print("Stop moving", end= '\n\r')
            agv.CLR(0,0)

        stdscr.refresh()
          

if __name__ == "__main__":
    curses.wrapper(main)
