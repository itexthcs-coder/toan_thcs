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


def bt_dang10_p2_b3_c6_ds6(self):
    # Dạng 10: Quy tắc dấu ngoặc với phân số: B = (a/b + c/d) - (e/b - g/d)
    while True:
        b, d = random.sample([5, 7, 8, 9, 11], 2)
        a = random.choice([i for i in range(1, b) if math.gcd(i, b) == 1])
        c = random.choice([i for i in range(1, d) if math.gcd(i, d) == 1])
        e = random.choice([i for i in range(1, b) if i != a and math.gcd(i, b) == 1])
        g = random.choice([i for i in range(1, d) if math.gcd(i, d) == 1])
        B = (Fraction(a, b) + Fraction(c, d)) - (Fraction(e, b) - Fraction(g, d))
        B_wrong = (Fraction(a, b) + Fraction(c, d)) - Fraction(e, b) - Fraction(g, d)
        if B != 0 and B.denominator > 1 and B_wrong != B and B_wrong.denominator > 1:
            break

    g1 = Fraction(a - e, b)
    g2 = Fraction(c + g, d)

    noidungcauhoi = ('Cho biểu thức $B = \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right) - \\left(\\dfrac{%s}{%s} - \\dfrac{%s}{%s}\\right)$. Xét tính đúng, sai của các khẳng định sau:' % (a, b, c, d, e, b, g, d))

    l1 = [
        ('\\True Khi bỏ dấu ngoặc có dấu $-$ đằng trước, ta được $B = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} - \\dfrac{%s}{%s} + \\dfrac{%s}{%s}$' % (a, b, c, d, e, b, g, d),
         'Đúng. Khi bỏ dấu ngoặc có dấu $-$ phía trước, phải đổi dấu mọi số hạng trong ngoặc: $+\\dfrac{%s}{%s}$ thành $-\\dfrac{%s}{%s}$ và $-\\dfrac{%s}{%s}$ thành $+\\dfrac{%s}{%s}$.' % (e, b, e, b, g, d, g, d)),
        ('Khi bỏ dấu ngoặc ta được $B = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} - \\dfrac{%s}{%s} - \\dfrac{%s}{%s}$' % (a, b, c, d, e, b, g, d),
         'Sai. Chưa đổi dấu số hạng $-\\dfrac{%s}{%s}$ khi bỏ ngoặc có dấu $-$ đằng trước.' % (g, d))
    ]
    l2 = [
        ('\\True Nhóm các phân số cùng mẫu cho ta hiệu hai phân số mẫu $%s$ bằng $\\dfrac{%s}{%s}$' % (b, g1.numerator, g1.denominator),
         'Đúng. $\\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (a, b, e, b, a - e, b, g1.numerator, g1.denominator)),
        ('Tổng hai phân số cùng mẫu $%s$ sau khi bỏ ngoặc bằng $\\dfrac{%s}{%s}$' % (b, a + e, b),
         'Sai. Số hạng $\\dfrac{%s}{%s}$ mang dấu $-$ nên phải tính $\\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (e, b, a, b, e, b, a - e, b))
    ]
    l3 = [
        ('\\True Tổng hai phân số cùng mẫu $%s$ sau khi bỏ ngoặc bằng $\\dfrac{%s}{%s}$' % (d, g2.numerator, g2.denominator),
         'Đúng. $\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (c, d, g, d, c + g, d, g2.numerator, g2.denominator)),
        ('Hai phân số có mẫu $%s$ sau khi bỏ ngoặc triệt tiêu cho nhau' % (d),
         'Sai. Sau khi bỏ ngoặc cả hai cùng mang dấu $+$ nên cộng lại thành $\\dfrac{%s}{%s}$.' % (c + g, d))
    ]
    l4 = [
        ('\\True Giá trị rút gọn của biểu thức $B$ là $\\dfrac{%s}{%s}$' % (B.numerator, B.denominator),
         'Đúng. $B = \\left(\\dfrac{%s}{%s} - \\dfrac{%s}{%s}\\right) + \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right) = \\dfrac{%s}{%s}$.' % (a, b, e, b, c, d, g, d, B.numerator, B.denominator)),
        ('Giá trị rút gọn của biểu thức $B$ là $\\dfrac{%s}{%s}$' % (B_wrong.numerator, B_wrong.denominator),
         'Sai. Kết quả này do quên đổi dấu khi phá ngoặc; giá trị đúng là $\\dfrac{%s}{%s}$.' % (B.numerator, B.denominator))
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
