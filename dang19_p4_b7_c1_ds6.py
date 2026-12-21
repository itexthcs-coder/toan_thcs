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

def bt_dang19_p4_b7_c1_ds6(self):
    a_val = random.randint(5, 10)
    b_val = random.randint(3, a_val - 1)
    c_val = random.randint(2, 6)
    s_tp = 2 * (a_val * b_val + b_val * c_val + a_val * c_val)
    vol = a_val * b_val * c_val

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (D) at (0,0);\n"
        "\\coordinate (C) at (3.2,0);\n"
        "\\coordinate (B) at (4.2,0.9);\n"
        "\\coordinate (A) at (1.0,0.9);\n"
        "\\coordinate (D1) at (0,1.8);\n"
        "\\coordinate (C1) at (3.2,1.8);\n"
        "\\coordinate (B1) at (4.2,2.7);\n"
        "\\coordinate (A1) at (1.0,2.7);\n"
        "\\draw[line width=1pt] (D)--(C)--(B)--(B1)--(A1)--(D1)--cycle;\n"
        "\\draw[line width=1pt] (D1)--(C1)--(B1) (C)--(C1);\n"
        "\\draw[line width=1pt, dashed] (D)--(A)--(B) (A)--(A1);\n"
        "\\node[below] at (1.6,0) {$a$};\n"
        "\\node[below right] at (3.7,0.45) {$b$};\n"
        "\\node[left] at (0,0.9) {$c$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Cho một thùng hàng dạng hình hộp chữ nhật có kích thước ba cạnh lần lượt là $a$, $b$, $c$ (dm) như hình vẽ sau:\n%s\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Viết biểu thức tính diện tích toàn phần $S$ và thể tích $V$ của hình hộp chữ nhật theo $a, b, c$.\n"
        "\\item Tính diện tích toàn phần và thể tích của thùng hàng khi $a = %s$ dm, $b = %s$ dm và $c = %s$ dm.\n"
        "\\end{enumEX}"
        % (tikz, a_val, b_val, c_val)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Hình hộp chữ nhật gồm $3$ cặp mặt đối diện là các hình chữ nhật bằng nhau, nên biểu thức tính diện tích toàn phần là:\\\\\n"
        "$S = 2 \\cdot (a \\cdot b + b \\cdot c + c \\cdot a)$ ($\\text{dm}^2$).\\\\\n"
        "Biểu thức tính thể tích là: $V = a \\cdot b \\cdot c$ ($\\text{dm}^3$).\n"
        "\\item Thay $a = %s$, $b = %s$, $c = %s$ vào hai biểu thức trên:\\\\\n"
        "$S = 2 \\cdot (%s \\cdot %s + %s \\cdot %s + %s \\cdot %s) = 2 \\cdot (%s + %s + %s) = 2 \\cdot %s = %s$ ($\\text{dm}^2$).\\\\\n"
        "$V = %s \\cdot %s \\cdot %s = %s$ ($\\text{dm}^3$).\n"
        "\\end{enumEX}"
        % (a_val, b_val, c_val, a_val, b_val, b_val, c_val, c_val, a_val, a_val * b_val, b_val * c_val, c_val * a_val, a_val * b_val + b_val * c_val + c_val * a_val, s_tp, a_val, b_val, c_val, vol)
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
