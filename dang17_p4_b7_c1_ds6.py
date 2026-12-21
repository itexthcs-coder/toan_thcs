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

def bt_dang17_p4_b7_c1_ds6(self):
    c_len = random.randint(2, 6)
    a_val = random.randint(4, 10)
    area = a_val * (2 * a_val + c_len)
    perim = 2 * (3 * a_val + c_len)

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (D) at (0,0);\n"
        "\\coordinate (C) at (4.8,0);\n"
        "\\coordinate (B) at (4.8,1.8);\n"
        "\\coordinate (A) at (0,1.8);\n"
        "\\coordinate (E) at (1.8,0);\n"
        "\\coordinate (F) at (1.8,1.8);\n"
        "\\coordinate (G) at (3.6,0);\n"
        "\\coordinate (H) at (3.6,1.8);\n"
        "\\draw[line width=1pt] (D)--(C)--(B)--(A)--cycle;\n"
        "\\draw[line width=1pt] (E)--(F) (G)--(H);\n"
        "\\fill (A) circle (1pt) node[above left] {$A$};\n"
        "\\fill (B) circle (1pt) node[above right] {$B$};\n"
        "\\fill (C) circle (1pt) node[below right] {$C$};\n"
        "\\fill (D) circle (1pt) node[below left] {$D$};\n"
        "\\node[left] at (0,0.9) {$a$};\n"
        "\\node[above] at (0.9,1.8) {$a$};\n"
        "\\node[above] at (2.7,1.8) {$a$};\n"
        "\\node[above] at (4.2,1.8) {$%s$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    ) % (c_len)

    noidungcauhoi = (
        "Một mảnh đất hình chữ nhật $ABCD$ được chia thành hai hình vuông cạnh $a$ (m) và một hình chữ nhật nhỏ chiều rộng $%s$ (m) như hình vẽ bên dưới:\n%s\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Lập biểu thức tính diện tích và biểu thức tính chu vi của mảnh đất $ABCD$ theo $a$.\n"
        "\\item Tính diện tích và chu vi của mảnh đất $ABCD$ khi $a = %s$ m.\n"
        "\\end{enumEX}"
        % (c_len, tikz, a_val)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Chiều rộng mảnh đất là $a$ (m), chiều dài là $a + a + %s = 2a + %s$ (m).\\\\\n"
        "Biểu thức tính diện tích hình chữ nhật $ABCD$ là: $S = a \\cdot (2a + %s)$ (hay $2a^2 + %sa$) ($\\text{m}^2$).\\\\\n"
        "Biểu thức tính chu vi hình chữ nhật $ABCD$ là: $C = 2 \\cdot (a + 2a + %s) = 2 \\cdot (3a + %s)$ (m).\n"
        "\\item Thay $a = %s$ vào các biểu thức trên:\\\\\n"
        "Diện tích mảnh đất là: $S = %s \\cdot (2 \\cdot %s + %s) = %s \\cdot %s = %s$ ($\\text{m}^2$).\\\\\n"
        "Chu vi mảnh đất là: $C = 2 \\cdot (3 \\cdot %s + %s) = 2 \\cdot %s = %s$ (m).\n"
        "\\end{enumEX}"
        % (c_len, c_len, c_len, c_len, c_len, c_len, a_val, a_val, a_val, c_len, a_val, 2 * a_val + c_len, area, a_val, c_len, 3 * a_val + c_len, perim)
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
