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

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

def bt_dang15_p1_b3_c2_ds6(self):
    # Factor A = 4^m * 9^n or 4^m * 6^n or 9^m * 15^n
    case = random.choice([1, 2, 3])
    if case == 1:
        m = random.randint(3, 6)
        n = random.randint(3, 7)
        expr = "4^{%s} \\cdot 9^{%s}" % (m, n)
        da = "$2^{%s} \\cdot 3^{%s}$" % (2 * m, 2 * n)
        wrongs = [
            "$2^{%s} \\cdot 3^{%s}$" % (m, n),
            "$2^{%s} \\cdot 3^{%s}$" % (2 * m, n),
            "$2^{%s} \\cdot 3^{%s}$" % (m + 2, n + 2)
        ]
        loigiai = "Ta có $4 = 2^2$ và $9 = 3^2$, nên $4^{%s} \\cdot 9^{%s} = (2^2)^{%s} \\cdot (3^2)^{%s} = 2^{%s} \\cdot 3^{%s}$." % (m, n, m, n, 2 * m, 2 * n)
    elif case == 2:
        m = random.randint(2, 4)
        n = random.randint(2, 5)
        while m == n:
            n += 1
        expr = "4^{%s} \\cdot 6^{%s}" % (m, n)
        e2 = 2 * m + n
        da = "$2^{%s} \\cdot 3^{%s}$" % (e2, n)
        wrongs = [
            "$2^{%s} \\cdot 3^{%s}$" % (2 * m, n),
            "$2^{%s} \\cdot 3^{%s}$" % (m + n, n),
            "$2^{%s} \\cdot 6^{%s}$" % (2 * m, n)
        ]
        loigiai = "Ta viết $4 = 2^2$ và $6 = 2 \\cdot 3$. Khi đó $4^{%s} \\cdot 6^{%s} = 2^{%s} \\cdot 2^{%s} \\cdot 3^{%s} = 2^{%s} \\cdot 3^{%s}$." % (m, n, 2 * m, n, n, e2, n)
    else:
        m = random.randint(2, 4)
        n = random.randint(2, 5)
        while m == n:
            n += 1
        expr = "9^{%s} \\cdot 15^{%s}" % (m, n)
        e3 = 2 * m + n
        da = "$3^{%s} \\cdot 5^{%s}$" % (e3, n)
        wrongs = [
            "$3^{%s} \\cdot 5^{%s}$" % (2 * m, n),
            "$3^{%s} \\cdot 5^{%s}$" % (m + n, n),
            "$3^{%s} \\cdot 15^{%s}$" % (2 * m, n)
        ]
        loigiai = "Ta có $9 = 3^2$ và $15 = 3 \\cdot 5$. Khi đó $9^{%s} \\cdot 15^{%s} = 3^{%s} \\cdot 3^{%s} \\cdot 5^{%s} = 3^{%s} \\cdot 5^{%s}$." % (m, n, 2 * m, n, n, e3, n)
    noidungcauhoi = "Phân tích biểu thức $A = %s$ ra thừa số nguyên tố, ta thu được kết quả là" % (expr)
    list_1 = wrongs + ["\\True " + da]
    random.shuffle(list_1)
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\choice \n'
        '{' + str(list_1[0]) + '}\n'
        '{' + str(list_1[1]) + '}\n'
        '{' + str(list_1[2]) + '}\n'
        '{' + str(list_1[3]) + '}\n'
        '\\loigiai{' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
