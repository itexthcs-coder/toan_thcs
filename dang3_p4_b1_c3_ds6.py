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
    sign = "-" if n < 0 else ""
    s = str(abs(n))
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return sign + '\\,'.join(reversed(res))

def bt_dang3_p4_b1_c3_ds6(self):
    b_val = random.choice([-5, -4])
    e_val = -2
    d_val = 0
    c_val = random.choice([3, 4])
    a_val = 6
    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[->, line width=1pt] (-6,0)--(6.8,0);\n"
        "\\foreach \\x in {-5,-4,-3,-2,-1,0,1,2,3,4,5,6} {\\draw[line width=1pt] (\\x,0.12)--(\\x,-0.12);}\n"
        "\\fill (0,0) circle (1.8pt) node[below=4pt] {$0$} node[above=4pt] {$D$};\n"
        "\\fill (-1,0) circle (1.5pt) node[below=4pt] {$-1$};\n"
        "\\fill (1,0) circle (1.5pt) node[below=4pt] {$1$};\n"
        "\\fill (%s,0) circle (2pt) node[above=4pt] {$B$};\n"
        "\\fill (-2,0) circle (2pt) node[above=4pt] {$E$};\n"
        "\\fill (%s,0) circle (2pt) node[above=4pt] {$C$};\n"
        "\\fill (6,0) circle (2pt) node[above=4pt] {$A$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
    ) % (b_val, c_val)
    noidungcauhoi = (
        "Cho trục số và các điểm $A, B, C, D, E$ như hình vẽ dưới đây:\n" + tikz +
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Các điểm $A, B, C, D$ và $E$ biểu diễn những số nguyên nào?\n"
        "\\item Tính khoảng cách giữa các cặp điểm: $B$ và $E$; $E$ và $C$; $B$ và $A$.\n"
        "\\end{enumEX}"
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Đếm số đoạn đơn vị tính từ điểm gốc $D$ ($0$), ta có:\\\\"
        "Điểm $A$ biểu diễn số $6$; điểm $B$ biểu diễn số $%s$; điểm $C$ biểu diễn số $%s$; điểm $D$ biểu diễn số $0$; điểm $E$ biểu diễn số $-2$.\n"
        "\\item Tính khoảng cách giữa các cặp điểm:\\\\"
        "- Khoảng cách giữa $B (%s)$ và $E (-2)$ là $%s - 2 = %s$ đơn vị.\\\\"
        "- Khoảng cách giữa $E (-2)$ và $C (%s)$ là $2 + %s = %s$ đơn vị.\\\\"
        "- Khoảng cách giữa $B (%s)$ và $A (6)$ là $%s + 6 = %s$ đơn vị.\n"
        "\\end{enumEX}"
        % (b_val, c_val, b_val, -b_val, -b_val - 2, c_val, c_val, 2 + c_val, b_val, -b_val, -b_val + 6)
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
