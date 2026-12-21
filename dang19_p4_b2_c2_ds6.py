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

def bt_dang19_p4_b2_c2_ds6(self):
    # Path game grid in TikZ (fixed 4x2 grid of nodes, inspired by Thử thách nhỏ p.36)!
    # Valid path: Start(5 -> blocked, or Start at 24 -> 72 -> 2020 -> 54 -> 6 or custom!)
    # Let's build clean 2x4 grid (row1: n11, n12, n13, n14; row2: n21, n22, n23, n24) with guaranteed unique/clear path of multiples of 2 or 3!
    n11 = 6 * random.randint(3, 9)           # Start: div 2 and 3
    n12 = 6 * random.randint(4, 12) + 2      # div 2
    n13 = 6 * random.randint(5, 11) + 1      # blocked (neither 2 nor 3)
    n14 = 6 * random.randint(3, 10) + 5      # blocked
    n21 = 6 * random.randint(3, 10) + 1      # blocked
    n22 = 6 * random.randint(4, 12) + 3      # div 3
    n23 = random.randint(102, 340) * 10      # div 2
    n24 = 9 * random.randint(4, 11)          # End: div 3 (and 9)

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt] (0,1.6)--(5.4,1.6) (0,0)--(5.4,0);\n"
        "\\draw[line width=1pt] (0,0)--(0,1.6) (1.8,0)--(1.8,1.6) (3.6,0)--(3.6,1.6) (5.4,0)--(5.4,1.6);\n"
        "\\node[fill=white, draw, line width=1pt, circle, minimum size=20pt] at (0,1.6) {$%s$};\n"
        "\\node[fill=white, draw, line width=1pt, circle, minimum size=20pt] at (1.8,1.6) {$%s$};\n"
        "\\node[fill=white, draw, line width=1pt, circle, minimum size=20pt] at (3.6,1.6) {$%s$};\n"
        "\\node[fill=white, draw, line width=1pt, circle, minimum size=20pt] at (5.4,1.6) {$%s$};\n"
        "\\node[fill=white, draw, line width=1pt, circle, minimum size=20pt] at (0,0) {$%s$};\n"
        "\\node[fill=white, draw, line width=1pt, circle, minimum size=20pt] at (1.8,0) {$%s$};\n"
        "\\node[fill=white, draw, line width=1pt, circle, minimum size=20pt] at (3.6,0) {$%s$};\n"
        "\\node[fill=white, draw, line width=1pt, circle, minimum size=20pt] at (5.4,0) {$%s$};\n"
        "\\node[above] at (0,2.1) {Xuất phát};\n"
        "\\node[below] at (5.4,-0.5) {Siêu thị};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    ) % (n11, n12, n13, n14, n21, n22, n23, n24)

    noidungcauhoi = (
        "Bạn Hà xuất phát từ ô mang số $%s$ để tìm đường đến siêu thị tại ô mang số $%s$ theo các đoạn thẳng nối giữa các ô trong sơ đồ sau:\n%s\n"
        "Biết rằng bạn Hà chỉ có thể đi qua các ô chứa số chia hết cho $2$ hoặc chia hết cho $3$ và mỗi ô chỉ đi qua một lần.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Hãy liệt kê các ô có thể đi qua được (nêu rõ số đó chia hết cho $2$ hay chia hết cho $3$) và các ô bị chặn.\n"
        "\\item Viết lộ trình hợp lệ theo thứ tự các số để bạn Hà đi từ ô xuất phát đến siêu thị.\n"
        "\\end{enumEX}"
        % (n11, n24, tikz)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Kiểm tra dấu hiệu chia hết cho $2$ và cho $3$ tại các ô:\\\\\n"
        "- Các ô đi qua được: $%s$ (chia hết cho $2$ và $3$); $%s$ (chia hết cho $2$); $%s$ (chia hết cho $3$); $%s$ (chia hết cho $2$); $%s$ (chia hết cho $3$).\\\\\n"
        "- Các ô bị chặn (không chia hết cho cả $2$ và $3$) gồm: $%s; %s; %s$.\n"
        "\\item Lộ trình hợp lệ để bạn Hà đến được siêu thị là:\\\\\n"
        "$%s \\to %s \\to %s \\to %s \\to %s$.\n"
        "\\end{enumEX}"
        % (n11, n12, n22, n23, n24, n13, n14, n21, n11, n12, n22, n23, n24)
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
