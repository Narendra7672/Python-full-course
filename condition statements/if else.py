# if else condition statement:
"""
* if the condition is true the code block under the if brach is executed
 and the code block under the else branch is skipped.

 * if the condition is false the code block under the else branch is executed
   and the code block under the if brach is skipped """


w = input("Give w:")
if (w == "sunny"):
    print("play cricket")
else:
    print("play robot")   

x = int(input("give x:"))
if (x > 5):
    print("x is greater the 5")
else:
    print("x is 5 or less")     

# example3

import wx
class MyFrame(wx.Frame):
    def __intt__(self):
        super(),__init__(parent=none, title="if-elseexample")
        panel = wx.panel(self)

        self.text = wx.statictwxt(panel, label="click the button",pos=(20,20))
        button.bind(wx.EVT_BUTTON, self.on_button_click)
        self.number = 8
    def on_button_click(self, event):
          if self.number > 10:
               self.text.setlabel("number is greater than 10") 
          else:           
               self.text.setlabel("number is 10 or less")



app = wx.App(false)
frame = myframe()
frame.show()
app.mainloop()     
import wx

class MyFrame(wx.Frame):
    def _init_(self):
        super()._init_(parent=None, title="If-Else Example")
        panel = wx.Panel(self)

        self.text = wx.StaticText(panel, label="Click the button", pos=(20, 20))
        button = wx.Button(panel, label="Check Number", pos=(20, 50))
        button.Bind(wx.EVT_BUTTON, self.on_button_click)

        self.number = 8  # Example number to check

    def on_button_click(self, event):
        if self.number > 10:
            self.text.SetLabel("Number is greater than 10")
        else:
            self.text.SetLabel("Number is 10 or less")

app = wx.App(False)
frame = MyFrame()
frame.Show()
app.MainLoop()


