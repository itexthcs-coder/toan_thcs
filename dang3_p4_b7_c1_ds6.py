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

def bt_dang3_p4_b7_c1_ds6(self):
    e1 = random.choice([2, 3])
    c1 = random.randint(3, 6)
    d1 = (e1 ** 3) // c1 + random.randint(2, 5)
    b1 = random.randint(2, 4)
    a1 = random.randint(2, 10)
    k1 = random.randint(3, 8)
    in_r1 = c1 * d1 - (e1 ** 3)
    in_sq1 = a1 + b1 * in_r1
    valA = in_sq1 * k1

    a2 = random.choice([2, 3])
    b2 = random.choice([2, 4])
    m2 = random.choice([3, 5, 7, 9])
    x2 = random.randint(5, 9)
    y2 = random.randint(2, x2 - 2)
    sq2 = (x2 - y2) ** 2
    d2 = sq2 + random.randint(6, 20)
    while ((a2 ** 3) + b2 * (d2 - sq2)) % m2 != 0:
        d2 += 1
    in_sq2 = d2 - sq2
    in_cur2 = (a2 ** 3) + b2 * in_sq2
    valB = in_cur2 // m2

    exprA = "[%s + %s \\cdot (%s \\cdot %s - %s^3)] \\cdot %s" % (a1, b1, c1, d1, e1, k1)
    exprB = "\\{%s^3 + %s \\cdot [%s - (%s - %s)^2]\\} : %s" % (a2, b2, d2, x2, y2, m2)

    noidungcauhoi = (
        "Tính giá trị của các biểu thức sau (trình bày rõ từng bước theo thứ tự thực hiện phép tính):\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item $A = %s$.\n"
        "\\item $B = %s$.\n"
        "\\end{enumEX}"
        % (exprA, exprB)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Thực hiện trong ngoặc tròn trước, rồi đến ngoặc vuông, cuối cùng nhân bên ngoài:\\\\\n"
        "$A = [%s + %s \\cdot (%s - %s)] \\cdot %s = [%s + %s \\cdot %s] \\cdot %s = [%s + %s] \\cdot %s = %s \\cdot %s = %s$.\n"
        "\\item Thực hiện theo thứ tự $( ) \\to [ ] \\to \\{ \\}$, cuối cùng là phép chia:\\\\\n"
        "$B = \\{%s + %s \\cdot [%s - %s^2]\\} : %s = \\{%s + %s \\cdot [%s - %s]\\} : %s$\\\\\n"
        "$= \\{%s + %s \\cdot %s\\} : %s = \\{%s + %s\\} : %s = %s : %s = %s$.\n"
        "\\end{enumEX}"
        % (
            a1, b1, c1 * d1, e1 ** 3, k1, a1, b1, in_r1, k1, a1, b1 * in_r1, k1, in_sq1, k1, valA,
            a2 ** 3, b2, d2, x2 - y2, m2, a2 ** 3, b2, d2, sq2, m2,
            a2 ** 3, b2, in_sq2, m2, a2 ** 3, b2 * in_sq2, m2, in_cur2, m2, valB
        )
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
