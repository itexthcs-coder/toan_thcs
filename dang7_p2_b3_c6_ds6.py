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


def bt_dang7_p2_b3_c6_ds6(self):
    # Dạng 7: Tìm x biết x + a/b = c/d + e/f (phân tích từng bước)
    while True:
        b, d, f = random.sample([3, 4, 5, 6, 8, 10], 3)
        if math.lcm(b, d, f) > 60:
            continue
        a = random.choice([i for i in range(-b + 1, b) if i != 0 and math.gcd(abs(i), b) == 1])
        c = random.choice([i for i in range(1, d) if math.gcd(i, d) == 1])
        e = random.choice([i for i in range(-f + 1, f) if i != 0 and math.gcd(abs(i), f) == 1])
        rhs = Fraction(c, d) + Fraction(e, f)
        x_val = rhs - Fraction(a, b)
        x_wrong = rhs + Fraction(a, b)
        if rhs != 0 and rhs.denominator > 1 and x_val != 0 and x_val.denominator > 1 and x_wrong.denominator > 1:
            break

    mc_r = math.lcm(d, f)
    noidungcauhoi = ('Tìm phân số $x$ biết $x + \\dfrac{%s}{%s} = \\dfrac{%s}{%s} + \\dfrac{%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (a, b, c, d, e, f))

    l1 = [
        ('\\True Giá trị rút gọn của vế phải là $\\dfrac{%s}{%s}$' % (rhs.numerator, rhs.denominator),
         'Đúng. Quy đồng mẫu chung $%s$, ta tính được $\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (mc_r, c, d, e, f, rhs.numerator, rhs.denominator)),
        ('Giá trị của vế phải bằng $\\dfrac{%s}{%s}$' % (c + e, d + f),
         'Sai. Phải quy đồng mẫu chung $%s$, kết quả đúng là $\\dfrac{%s}{%s}$.' % (mc_r, rhs.numerator, rhs.denominator))
    ]
    l2 = [
        ('\\True Muốn tìm $x$, ta tính $x = \\dfrac{%s}{%s} - \\dfrac{%s}{%s}$' % (rhs.numerator, rhs.denominator, a, b),
         'Đúng. Số hạng chưa biết bằng tổng trừ đi số hạng đã biết.'),
        ('Muốn tìm $x$, ta tính $x = \\dfrac{%s}{%s} + \\dfrac{%s}{%s}$' % (rhs.numerator, rhs.denominator, a, b),
         'Sai. Vì đang là phép cộng $x + \\dfrac{%s}{%s}$ nên chuyển sang tìm $x$ phải thực hiện phép trừ.' % (a, b))
    ]
    l3 = [
        ('\\True Giá trị của phân số $x$ (dạng tối giản) là $\\dfrac{%s}{%s}$' % (x_val.numerator, x_val.denominator),
         'Đúng. $x = \\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (rhs.numerator, rhs.denominator, a, b, x_val.numerator, x_val.denominator)),
        ('Giá trị của $x$ bằng $\\dfrac{%s}{%s}$' % (x_wrong.numerator, x_wrong.denominator),
         'Sai. Kết quả đúng phải là $x = \\dfrac{%s}{%s}$.' % (x_val.numerator, x_val.denominator))
    ]
    l4 = [
        ('\\True Số đối của $x$ là $\\dfrac{%s}{%s}$' % (-x_val.numerator, x_val.denominator),
         'Đúng. Vì $x = \\dfrac{%s}{%s}$ nên số đối của $x$ là $\\dfrac{%s}{%s}$.' % (x_val.numerator, x_val.denominator, -x_val.numerator, x_val.denominator)),
        ('Tổng $x + \\left(-\\dfrac{%s}{%s}\\right)$ bằng $0$' % (x_wrong.numerator, x_wrong.denominator),
         'Sai. Vì $x = \\dfrac{%s}{%s} \\neq \\dfrac{%s}{%s}$ nên tổng này khác $0$.' % (x_val.numerator, x_val.denominator, x_wrong.numerator, x_wrong.denominator))
    ]

    while True:
        ds = [random.choice(l1), random.choice(l2), random.choice(l3), random.choice(l4)]
        if 1 <= sum(1 for o, _ in ds if o.startswith('\\True ')) <= 3:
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
