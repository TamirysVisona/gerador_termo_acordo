import tkinter as tk

from interface import GeradorTermosApp


def main():
    root = tk.Tk()

    GeradorTermosApp(
        root
    )

    root.mainloop()


if __name__ == "__main__":
    main()