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


def bt_dang11_p2_b3_c6_ds6(self):
    # Dạng 11: Tìm các số nguyên x thỏa mãn bất đẳng thức kép chứa tổng và hiệu phân số
    while True:
        b, d = random.sample([3, 4, 5, 6], 2)
        f, h = random.sample([3, 4, 5, 6], 2)
        a = random.choice([i for i in range(-2 * b + 1, 0) if math.gcd(abs(i), b) == 1])
        c = random.choice([i for i in range(-2 * d + 1, 0) if math.gcd(abs(i), d) == 1])
        e = random.choice([i for i in range(b + 1, 3 * f) if math.gcd(i, f) == 1])
        g = random.choice([i for i in range(1, h) if math.gcd(i, h) == 1])
        low_f = Fraction(a, b) + Fraction(c, d)
        high_f = Fraction(e, f) - Fraction(g, h)
        xs = [xv for xv in range(-10, 11) if low_f < xv < high_f]
        if low_f.denominator > 1 and high_f.denominator > 1 and 3 <= len(xs) <= 5:
            break

    xs_str = '; '.join([str(xv) for xv in xs])
    sum_xs = sum(xs)
    sum_expr = ' + '.join(['(%s)' % xv if xv < 0 else str(xv) for xv in xs])

    noidungcauhoi = ('Tìm các số nguyên $x$ thỏa mãn $\\dfrac{%s}{%s} + \\dfrac{%s}{%s} < x < \\dfrac{%s}{%s} - \\dfrac{%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (a, b, c, d, e, f, g, h))

    l1 = [
        ('\\True Tổng $\\dfrac{%s}{%s} + \\dfrac{%s}{%s}$ bằng $\\dfrac{%s}{%s}$' % (a, b, c, d, low_f.numerator, low_f.denominator),
         'Đúng. Quy đồng mẫu rồi cộng ta được cận dưới $\\dfrac{%s}{%s}$.' % (low_f.numerator, low_f.denominator)),
        ('Tổng $\\dfrac{%s}{%s} + \\dfrac{%s}{%s}$ là một số nguyên' % (a, b, c, d),
         'Sai. Tổng bằng $\\dfrac{%s}{%s}$, không phải số nguyên.' % (low_f.numerator, low_f.denominator))
    ]
    l2 = [
        ('\\True Hiệu $\\dfrac{%s}{%s} - \\dfrac{%s}{%s}$ bằng $\\dfrac{%s}{%s}$' % (e, f, g, h, high_f.numerator, high_f.denominator),
         'Đúng. Quy đồng mẫu rồi trừ ta được cận trên $\\dfrac{%s}{%s}$.' % (high_f.numerator, high_f.denominator)),
        ('Hiệu $\\dfrac{%s}{%s} - \\dfrac{%s}{%s}$ lớn hơn $%s$' % (e, f, g, h, xs[-1] + 2),
         'Sai. Ta có $\\dfrac{%s}{%s} < %s$.' % (high_f.numerator, high_f.denominator, xs[-1] + 1))
    ]
    l3 = [
        ('\\True Có tất cả $%s$ số nguyên $x$ thỏa mãn điều kiện đã cho' % (len(xs)),
         'Đúng. Vì $\\dfrac{%s}{%s} < x < \\dfrac{%s}{%s}$ và $x \\in \\mathbb{Z}$ nên $x \\in \\{%s\\}$, gồm $%s$ giá trị.' % (low_f.numerator, low_f.denominator, high_f.numerator, high_f.denominator, xs_str, len(xs))),
        ('Chỉ có $%s$ số nguyên $x$ thỏa mãn điều kiện đã cho' % (len(xs) - 1),
         'Sai. Liệt kê đủ các số nguyên trong khoảng ta có $x \\in \\{%s\\}$, gồm $%s$ giá trị.' % (xs_str, len(xs)))
    ]
    l4 = [
        ('\\True Tổng tất cả các số nguyên $x$ thỏa mãn điều kiện trên bằng $%s$' % (sum_xs),
         'Đúng. Tổng các giá trị tìm được là: $%s = %s$.' % (sum_expr, sum_xs)),
        ('Tổng tất cả các số nguyên $x$ thỏa mãn điều kiện trên bằng $%s$' % (sum_xs + 3),
         'Sai. Tổng đúng là $%s = %s$.' % (sum_expr, sum_xs))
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
