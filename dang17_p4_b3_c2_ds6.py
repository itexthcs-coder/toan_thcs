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

def bt_dang17_p4_b3_c2_ds6(self):
    # Path through primes in TikZ 2x4 grid (inspired by Thử thách nhỏ p.39 B10.pdf)
    p1 = random.choice([5, 7, 11])
    p2 = random.choice([13, 19, 23])
    p3 = random.choice([29, 31, 37])
    p4 = random.choice([41, 43, 47])
    c1 = random.choice([21, 27, 39, 51])
    c2 = random.choice([35, 65, 95, 105])
    c3 = random.choice([2018, 2020, 1954])

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt] (0,1.6)--(5.4,1.6) (0,0)--(5.4,0);\n"
        "\\draw[line width=1pt] (0,0)--(0,1.6) (1.8,0)--(1.8,1.6) (3.6,0)--(3.6,1.6) (5.4,0)--(5.4,1.6);\n"
        "\\node[fill=white, draw, line width=1pt, rectangle, minimum width=30pt, minimum height=18pt] at (0,1.6) {$%s$};\n"
        "\\node[fill=white, draw, line width=1pt, rectangle, minimum width=30pt, minimum height=18pt] at (1.8,1.6) {$%s$};\n"
        "\\node[fill=white, draw, line width=1pt, rectangle, minimum width=30pt, minimum height=18pt] at (3.6,1.6) {$%s$};\n"
        "\\node[fill=white, draw, line width=1pt, rectangle, minimum width=30pt, minimum height=18pt] at (5.4,1.6) {$%s$};\n"
        "\\node[fill=white, draw, line width=1pt, rectangle, minimum width=30pt, minimum height=18pt] at (0,0) {$%s$};\n"
        "\\node[fill=white, draw, line width=1pt, rectangle, minimum width=30pt, minimum height=18pt] at (1.8,0) {$%s$};\n"
        "\\node[fill=white, draw, line width=1pt, rectangle, minimum width=30pt, minimum height=18pt] at (3.6,0) {$%s$};\n"
        "\\node[fill=white, draw, line width=1pt, rectangle, minimum width=30pt, minimum height=18pt] at (5.4,0) {$2$};\n"
        "\\node[above] at (0,2.05) {Xuất phát};\n"
        "\\node[below] at (5.4,-0.45) {Rạp phim};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    ) % (p1, p2, c1, fmt_int_space(c3), c2, p3, p4)

    noidungcauhoi = (
        "Bạn Hà xuất phát từ ô mang số $%s$ tìm đường đến Rạp chiếu phim tại ô mang số $2$ theo các đường nối giữa các ô liền kề trong sơ đồ sau:\n%s\n"
        "Biết rằng bạn Hà chỉ có thể đi qua các ô chứa số nguyên tố.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Hãy phân loại tất cả các số trong sơ đồ trên thành hai nhóm: số nguyên tố và hợp số (nêu lí do cho các hợp số).\n"
        "\\item Viết lộ trình đúng giúp bạn Hà đi đến được Rạp chiếu phim và tính tổng các số trên lộ trình đó.\n"
        "\\end{enumEX}"
        % (p1, tikz)
    )
    total_path = p1 + p2 + p3 + p4 + 2
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Phân loại các số:\\\\\n"
        "- Các số nguyên tố: $%s; %s; %s; %s; 2$.\\\\\n"
        "- Các hợp số: $%s$ (chia hết cho $3$); $%s$ (chia hết cho $5$); $%s$ (chia hết cho $2$).\n"
        "\\item Lộ trình hợp lệ qua các ô chứa số nguyên tố là: $%s \\to %s \\to %s \\to %s \\to 2$.\\\\\n"
        "Tổng các số trên lộ trình đó là: $%s + %s + %s + %s + 2 = %s$.\n"
        "\\end{enumEX}"
        % (p1, p2, p3, p4, c1, c2, fmt_int_space(c3), p1, p2, p3, p4, p1, p2, p3, p4, total_path)
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
