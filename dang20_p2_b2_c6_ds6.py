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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D

def bt_dang20_p2_b2_c6_ds6(self):
    # Dạng 20: Bài toán thực tế sắp xếp kích thước cờ lê / ốc vít và đổi hỗn số (TikZ)
    # 5 co le co duong kinh: 9/10, 4/5, 3/2, 6/5, 1/2 (hoac bo tuong tu)
    cfgs = [
        [(9, 10), (4, 5), (3, 2), (6, 5), (1, 2)],     # MC = 10: 9, 8, 15, 12, 5
        [(7, 10), (3, 5), (3, 2), (6, 5), (2, 5)],     # MC = 10: 7, 6, 15, 12, 4
        [(11, 12), (5, 6), (4, 3), (3, 4), (1, 2)]     # MC = 12: 11, 10, 16, 9, 6
    ]
    raw = random.choice(cfgs)[:]
    mc = 1
    for t, m in raw:
        mc = math.lcm(mc, m)
    sorted_dec = sorted(raw, key=lambda x: Fraction(x[0], x[1]), reverse=True)
    largest = sorted_dec[0]
    smallest = sorted_dec[-1]
    ql = largest[0] // largest[1]
    rl = largest[0] % largest[1]

    # TikZ 5 thanh kich thuoc co dinh minh hoa 5 co le
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\foreach \\x/\\h/\\lbl in {0/0.9/1, 1.3/1.2/2, 2.6/1.5/3, 3.9/1.8/4, 5.2/2.1/5}{\n'
        '  \\fill[black!22] (\\x,0) rectangle (\\x+0.45,\\h);\n'
        '  \\draw[line width=1pt] (\\x,0) rectangle (\\x+0.45,\\h);\n'
        '  \\node at (\\x+0.22,-0.35) {Cỡ $\\lbl$};\n'
        '}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    list_str = ';\\; '.join(['\\dfrac{%s}{%s}\\text{ cm}' % (t, m) for t, m in raw])
    noidungcauhoi = ('Một bộ $5$ chiếc cờ lê dùng để vặn $5$ loại ốc vít có đường kính lần lượt là: $%s$ (minh họa thứ tự các cỡ chưa sắp xếp). Xét tính đúng, sai của các khẳng định sau:\n%s' % (list_str, tikz))

    l1 = [
        ('\\True Khi quy đồng cả $5$ phân số trên về mẫu chung nhỏ nhất là $%s$, mẫu số chung chia hết cho cả $5$ mẫu số đã cho' % (mc),
         'Đúng. Bội chung nhỏ nhất của cả $5$ mẫu số là $%s$, nên đều quy đồng được về mẫu chung $%s$.' % (mc, mc)),
        ('Mẫu số chung nhỏ nhất của cả $5$ phân số là $%s$' % (mc * 2),
         'Sai. Mẫu số chung nhỏ nhất của các phân số này là $%s$.' % (mc))
    ]
    l2 = [
        ('\\True Chiếc cờ lê vặn ốc vít lớn nhất ứng với đường kính $\\dfrac{%s}{%s}\\text{ cm} = %s\\dfrac{%s}{%s}\\text{ cm}$' % (largest[0], largest[1], ql, rl, largest[1]),
         'Đúng. Đường kính lớn nhất là $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}\\text{ cm}$, viết dưới dạng hỗn số dương bằng $%s\\dfrac{%s}{%s}\\text{ cm}$.' % (largest[0], largest[1], largest[0] * (mc // largest[1]), mc, ql, rl, largest[1])),
        ('Tất cả $5$ đường kính ốc vít trên đều nhỏ hơn $1\\text{ cm}$',
         'Sai. Có các phân số lớn hơn $1$ như $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$.' % (sorted_dec[0][0], sorted_dec[0][1], sorted_dec[1][0], sorted_dec[1][1]))
    ]
    l3 = [
        ('\\True Chiếc cờ lê vặn ốc vít nhỏ nhất có đường kính $\\dfrac{%s}{%s}\\text{ cm}$' % (smallest[0], smallest[1]),
         'Đúng. Quy đồng về mẫu chung $%s$, phân số có tử nhỏ nhất là $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}\\text{ cm}$.' % (mc, smallest[0] * (mc // smallest[1]), mc, smallest[0], smallest[1])),
        ('Chiếc cờ lê vặn ốc vít nhỏ nhất có đường kính $\\dfrac{%s}{%s}\\text{ cm}$' % (sorted_dec[3][0], sorted_dec[3][1]),
         'Sai. Đường kính nhỏ nhất trong bộ là $\\dfrac{%s}{%s}\\text{ cm}$.' % (smallest[0], smallest[1]))
    ]
    dec_seq = ';\\; '.join(['\\dfrac{%s}{%s}' % (x[0], x[1]) for x in sorted_dec])
    l4 = [
        ('\\True Sắp xếp $5$ đường kính theo thứ tự từ lớn đến bé ta được: $%s$' % (dec_seq),
         'Đúng. Khi quy đồng về cùng mẫu chung $%s$, tử số giảm dần cho ta thứ tự từ lớn đến bé là: $%s$.' % (mc, dec_seq)),
        ('Sắp xếp $5$ đường kính theo thứ tự từ lớn đến bé thì $\\dfrac{%s}{%s}$ đứng ngay sau $\\dfrac{%s}{%s}$' % (sorted_dec[2][0], sorted_dec[2][1], sorted_dec[0][0], sorted_dec[0][1]),
         'Sai. Đứng ngay sau $\\dfrac{%s}{%s}$ là $\\dfrac{%s}{%s}$, tiếp theo mới đến $\\dfrac{%s}{%s}$.' % (sorted_dec[0][0], sorted_dec[0][1], sorted_dec[1][0], sorted_dec[1][1], sorted_dec[2][0], sorted_dec[2][1]))
    ]

    while True:
        a1o, lg1 = random.choice(l1)
        a2o, lg2 = random.choice(l2)
        a3o, lg3 = random.choice(l3)
        a4o, lg4 = random.choice(l4)
        ds = [(a1o, lg1), (a2o, lg2), (a3o, lg3), (a4o, lg4)]
        if 1 <= sum(1 for o, _ in ds if o.startswith('\\True')) <= 3:
            break

    random.shuffle(ds)
    sa = [o for o, _ in ds]
    ss = [lg for _, lg in ds]

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(sa[0]) + '}\n'
               '{' + str(sa[1]) + '}\n'
               '{' + str(sa[2]) + '}\n'
               '{' + str(sa[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(ss[0]) + '\n'
               '\\item ' + str(ss[1]) + '\n'
               '\\item ' + str(ss[2]) + '\n'
               '\\item ' + str(ss[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
