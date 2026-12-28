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


def bt_dang4_p2_b3_c6_ds6(self):
    # Dạng 4: Phân tích phép trừ phân số âm khác mẫu (a/b - (-c)/d)
    while True:
        b, d = random.sample([4, 6, 8, 9, 10, 12], 2)
        if b % d == 0 or d % b == 0:
            continue
        mc = math.lcm(b, d)
        if mc > 36:
            continue
        a = random.choice([i for i in range(-b + 1, b) if i != 0 and math.gcd(abs(i), b) == 1])
        c = random.choice([i for i in range(1, d) if math.gcd(i, d) == 1])
        res = Fraction(a, b) - Fraction(-c, d)
        wrong_sub = Fraction(a, b) - Fraction(c, d)
        if res != 0 and res.denominator > 1 and wrong_sub != 0 and wrong_sub.denominator > 1:
            break

    k1, k2 = mc // b, mc // d
    n1, n2 = a * k1, c * k2

    noidungcauhoi = ('Cho phép tính $M = \\dfrac{%s}{%s} - \\dfrac{-%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (a, b, c, d))

    l1 = [
        ('\\True Phép trừ $M$ có thể viết thành phép cộng với số đối là $M = \\dfrac{%s}{%s} + \\dfrac{%s}{%s}$' % (a, b, c, d),
         'Đúng. Số đối của $\\dfrac{-%s}{%s}$ là $\\dfrac{%s}{%s}$, nên $M = \\dfrac{%s}{%s} + \\dfrac{%s}{%s}$.' % (c, d, c, d, a, b, c, d)),
        ('Phép trừ $M$ tương đương với phép tính $\\dfrac{%s}{%s} - \\dfrac{%s}{%s}$' % (a, b, c, d),
         'Sai. Phép trừ một phân số âm bằng phép cộng với phân số dương đối của nó: $M = \\dfrac{%s}{%s} + \\dfrac{%s}{%s}$.' % (a, b, c, d))
    ]
    l2 = [
        ('\\True Mẫu số chung nhỏ nhất của hai phân số trong phép tính là $%s$' % (mc),
         'Đúng. $\\text{BCNN}(%s, %s) = %s$.' % (b, d, mc)),
        ('Mẫu số chung nhỏ nhất của hai phân số trong phép tính là $%s$' % (b * d),
         'Sai. $%s$ là tích hai mẫu nhưng chưa nhỏ nhất; $\\text{BCNN}(%s, %s) = %s$.' % (b * d, b, d, mc))
    ]
    l3 = [
        ('\\True Giá trị rút gọn tối giản của $M$ bằng $\\dfrac{%s}{%s}$' % (res.numerator, res.denominator),
         'Đúng. $M = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (n1, mc, n2, mc, n1 + n2, mc, res.numerator, res.denominator)),
        ('Giá trị rút gọn của $M$ bằng $\\dfrac{%s}{%s}$' % (wrong_sub.numerator, wrong_sub.denominator),
         'Sai. Đã nhầm dấu khi bỏ dấu trừ trước phân số âm; kết quả đúng là $\\dfrac{%s}{%s}$.' % (res.numerator, res.denominator))
    ]
    l4 = [
        ('\\True Số đối của $M$ là $\\dfrac{%s}{%s}$' % (-res.numerator, res.denominator),
         'Đúng. Vì $M = \\dfrac{%s}{%s}$ nên số đối của $M$ là $\\dfrac{%s}{%s}$.' % (res.numerator, res.denominator, -res.numerator, res.denominator)),
        ('Số đối của $M$ lớn hơn $0$' if res > 0 else 'Số đối của $M$ nhỏ hơn $0$',
         'Sai. Vì $M = \\dfrac{%s}{%s}$ nên số đối của $M$ là $\\dfrac{%s}{%s}$.' % (res.numerator, res.denominator, -res.numerator, res.denominator))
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
