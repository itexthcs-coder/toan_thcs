import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang18_p4_b5_c8_hh6(self):
    # Real-world 3: Compa & hinh anh goc trong thuc te (Van dung 1 + H.8.47 SGK + TikZ)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (2.0,2.5);\n'
        '\\coordinate (A) at (0.6,0);\n'
        '\\coordinate (B) at (3.4,0);\n'
        '\\coordinate (M) at (2.0,0.8);\n'
        '\\draw[line width=1pt] (A)--(O)--(B);\n'
        '\\draw[line width=1pt] (1.65,1.87) arc (-120:-60:0.7);\n'
        '\\fill (O) circle (1.4pt) node[above] {$O$};\n'
        '\\fill (A) circle (1.2pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1.2pt) node[below right] {$B$};\n'
        '\\fill (M) circle (1.2pt) node[below] {$M$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    extra_examples = random.choice([
        'hai lưỡi của chiếc kéo đang mở và hai mép kề nhau của mặt bàn hình chữ nhật',
        'hai cánh cửa sổ mở ra từ bản lề và hai kim đồng hồ đang chạy',
        'hai cạnh góc vuông của ê-ke và hai nan hoa kề nhau của bánh xe đạp',
    ])
    noidungcauhoi = (
        'Mở chiếc compa ta thấy hình ảnh của một góc $\\widehat{AOB}$ (như hình vẽ minh họa dưới đây).\\\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy mô tả đỉnh, hai cạnh của góc tạo bởi chiếc compa, vị trí điểm $M$ trên hình vẽ; đồng thời nêu thêm hai hình ảnh về góc trong thực tế (chỉ rõ đỉnh và hai cạnh của mỗi góc đó).\n'
        '\\item So sánh hình ảnh góc tạo bởi compa trong hai trường hợp: khi mở rộng hai chân compa thẳng hàng về hai phía của khớp $O$ và khi khép chặt hai chân compa trùng vào nhau.\n'
        '\\end{enumEX}'
    ) % tikz
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chiếc compa đang mở gợi nên góc $\\widehat{AOB}$ với đỉnh là khớp xoay $O$ và hai cạnh là hai tia $OA, OB$ chứa hai chân compa; điểm $M$ nằm bên trong góc $\\widehat{AOB}$.\\\\\n'
        'Hai hình ảnh góc trong thực tế, ví dụ %s:\\\\\n'
        '- Với góc tạo bởi hai vật giao nhau/chung đầu mút, điểm nối chung là đỉnh của góc và hai tia dọc theo hai nhánh là hai cạnh của góc.\n'
        '\\item - Khi mở rộng hai chân compa thẳng hàng về hai phía của $O$, hai tia $OA, OB$ trở thành hai tia đối nhau nên tạo thành góc bẹt $\\widehat{AOB}$.\\\\\n'
        '- Khi khép chặt hai chân compa trùng vào nhau, hai tia $OA, OB$ trùng nhau nên không tạo thành góc bẹt.\n'
        '\\end{enumEX}'
    ) % extra_examples
    return _p4_wrap(noidungcauhoi, loigiai)
