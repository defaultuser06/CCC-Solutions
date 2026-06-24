import tkinter
import win32gui,win32con,win32api
import threading

class ClickThrough:
    def __init__(self,tkhwnd):
        win32gui.InitCommonControls()
        self.tkdc = win32gui.GetDC(tkhwnd)
        self.tkhwnd = tkhwnd
        self.hinst = win32api.GetModuleHandle(None)
        self.width = 0
        self.height = 0
        self.lastpos = []
        className = 'CTWindow'
        message_map = {
            win32con.WM_DESTROY: self.OnDestroy,
            win32con.WM_PAINT: self.Paint
        }
        wc = win32gui.WNDCLASS()
        wc.style = win32con.CS_HREDRAW | win32con.CS_VREDRAW
        wc.lpfnWndProc = message_map
        wc.lpszClassName = className
        win32gui.RegisterClass(wc)
        style = win32con.WS_OVERLAPPEDWINDOW
        self.hwnd = win32gui.CreateWindowEx(
            win32con.WS_EX_LAYERED | win32con.WS_EX_TRANSPARENT | win32con.WS_EX_TOPMOST,
            className,
            'Overlap',
            style,
            win32con.CW_USEDEFAULT,
            win32con.CW_USEDEFAULT,
            300,
            300,
            0,
            0,
            self.hinst,
            None
        )
        win32gui.SetLayeredWindowAttributes(self.hwnd, 0, 150, win32con.LWA_ALPHA)
        win32gui.UpdateWindow(self.hwnd)
        win32gui.ShowWindow(self.hwnd, win32con.SW_SHOW)

    def OnDestroy(self, hwnd, message, wparam, lparam):
        win32gui.SendMessage(win32con.WM_CLOSE,self.tkhwnd,0,0) # close original window too!
        win32gui.PostQuitMessage(0)
        return True
    
    def Paint(self,hwnd,message,wparam,lparam):
        hdc,pst = win32gui.BeginPaint(self.hwnd)
        win32gui.BitBlt(hdc,0,0,9999,9999,self.tkdc,0,0,win32con.SRCCOPY)
        win32gui.EndPaint(self.hwnd,pst)

        pos = list(win32gui.GetWindowRect(self.tkhwnd))

        if pos!=self.lastpos: # if window didn't move, don't update position, otherwise this lags taskbar
            win32gui.SetWindowPos(self.hwnd,0,pos[0],pos[1],pos[2]-pos[0],pos[3]-pos[1],win32con.SWP_NOZORDER)
            self.lastpos = pos

        win32gui.RedrawWindow(self.hwnd, None, None, win32con.RDW_INVALIDATE)
    
    def SetTitle(self,title):
        win32gui.SetWindowText(self.hwnd,title)


window = tkinter.Tk()
hwnd = window.winfo_id()
window.geometry("500x500")
window.attributes("-alpha",0)
window.overrideredirect(1)

def Transparent():
    ClickThrough(hwnd).SetTitle("Clickthrough test")
    win32gui.PumpMessages()

threading.Thread(target=Transparent,daemon=True).start()

t = tkinter.Label(window,text="")
t.pack()

n = 0

def activity():
    global n
    t.config(text=str(n))
    n+=1
    window.after(1000,activity)

activity()

window.mainloop()