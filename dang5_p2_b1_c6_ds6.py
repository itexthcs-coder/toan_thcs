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

def bt_dang5_p2_b1_c6_ds6(self):
    # Dạng 5: Tìm hai số nguyên x, y từ dãy hai phân số bằng nhau
    p = random.choice([-4, -3, -2, 2, 3, 4])
    q = random.choice([3, 5, 7])
    while math.gcd(abs(p), q) != 1:
        q = 5
    k0 = random.choice([2, 3])
    k1 = random.choice([-4, -2])
    k2 = random.choice([4, 5, 6])

    a, b = p * k0, q * k0
    x_ans, d1 = p * k1, q * k1
    c2, y_ans = p * k2, q * k2
    sum_xy = x_ans + y_ans

    noidungcauhoi = ('Cho các số nguyên $x, y$ thỏa mãn $\\dfrac{%s}{%s} = \\dfrac{x}{%s} = \\dfrac{%s}{y}$. Xét tính đúng, sai của các khẳng định sau:' % (a, b, d1, c2))

    l1 = [
        ('\\True Giá trị của $x$ bằng $%s$' % (x_ans),
         'Đúng. Từ $\\dfrac{%s}{%s} = \\dfrac{x}{%s}$, theo quy tắc bằng nhau: $%s \\cdot x = (%s) \\cdot (%s) = %s \\Rightarrow x = \\dfrac{%s}{%s} = %s$.' % (a, b, d1, b, a, d1, a * d1, a * d1, b, x_ans)),
        ('Giá trị của $x$ bằng $%s$' % (-x_ans),
         'Sai. Giải từ $%s \\cdot x = (%s) \\cdot (%s) = %s$ ta tìm được $x = %s$, không phải $%s$.' % (b, a, d1, a * d1, x_ans, -x_ans))
    ]
    l2 = [
        ('\\True Giá trị của $y$ bằng $%s$' % (y_ans),
         'Đúng. Từ $\\dfrac{%s}{%s} = \\dfrac{%s}{y}$ suy ra $(%s) \\cdot y = %s \\cdot (%s) = %s \\Rightarrow y = \\dfrac{%s}{%s} = %s$.' % (a, b, c2, a, b, c2, b * c2, b * c2, a, y_ans)),
        ('Giá trị của $y$ bằng $%s$' % (-y_ans),
         'Sai. Từ $(%s) \\cdot y = %s \\cdot (%s) = %s$ ta suy ra $y = %s$.' % (a, b, c2, b * c2, y_ans))
    ]
    same_sign = (x_ans * y_ans > 0)
    if same_sign:
        l3 = [
            ('\\True Hai số nguyên $x$ và $y$ tìm được cùng là số nguyên dương ($x = %s, y = %s$)' % (x_ans, y_ans),
             'Đúng. Do $x = %s > 0$ và $y = %s > 0$ nên $x$ và $y$ cùng là số nguyên dương.' % (x_ans, y_ans)),
            ('Hai số nguyên $x$ và $y$ tìm được trái dấu nhau',
             'Sai. Cả $x = %s$ và $y = %s$ đều lớn hơn $0$ nên chúng cùng dấu.' % (x_ans, y_ans))
        ]
    else:
        l3 = [
            ('\\True Hai số nguyên $x$ và $y$ tìm được trái dấu nhau ($x = %s, y = %s$)' % (x_ans, y_ans),
             'Đúng. Vì $x = %s < 0$ và $y = %s > 0$ nên $x$ và $y$ trái dấu nhau.' % (x_ans, y_ans)),
            ('Hai số nguyên $x$ và $y$ tìm được cùng là số nguyên âm',
             'Sai. Ta có $x = %s < 0$ còn $y = %s > 0$ nên chúng trái dấu nhau.' % (x_ans, y_ans))
        ]

    l4 = [
        ('\\True Tổng $x + y$ bằng $%s$' % (sum_xy),
         'Đúng. Ta có $x + y = (%s) + %s = %s$.' % (x_ans, y_ans, sum_xy)),
        ('Tổng $x + y$ bằng $%s$' % (sum_xy + 4),
         'Sai. Với $x = %s$ và $y = %s$, tổng $x + y = %s$.' % (x_ans, y_ans, sum_xy))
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
