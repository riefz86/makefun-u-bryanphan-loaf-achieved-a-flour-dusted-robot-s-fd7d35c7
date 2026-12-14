import os
import shutil

# The flour-dusted robot proudly hoisting its lopsided sourdough loaf.
ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "loaf.png")


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(ASSET, "/output/entry.png")


if __name__ == "__main__":
    main()
