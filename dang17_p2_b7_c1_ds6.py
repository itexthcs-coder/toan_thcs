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

def bt_dang17_p2_b7_c1_ds6(self):
    c_len = random.randint(1, 5)
    a_val = random.randint(3, 8)
    s_true = a_val * (2 * a_val + c_len)
    perim = 2 * (3 * a_val + c_len)

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (D) at (0,0);\n"
        "\\coordinate (C) at (4.5,0);\n"
        "\\coordinate (B) at (4.5,1.8);\n"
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
        "\\node[above] at (4.05,1.8) {$%s$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    ) % (c_len)

    noidungcauhoi = "Cho hình chữ nhật $ABCD$ được ghép bởi hai hình vuông cạnh $a$ cm và một hình chữ nhật nhỏ kích thước $a$ cm và $%s$ cm như hình vẽ sau:\n%s" % (c_len, tikz)
    list_nb = [
        ("\\True Chiều dài $AB$ của hình chữ nhật $ABCD$ được biểu thị bởi biểu thức $2a + %s$ (cm)" % (c_len),
         "Chiều dài $AB$ gồm hai đoạn bằng $a$ và một đoạn bằng $%s$, nên $AB = a + a + %s = 2a + %s$ (cm)." % (c_len, c_len, c_len)),
        ("Chiều dài $AB$ của hình chữ nhật $ABCD$ được biểu thị bởi biểu thức $a + %s$ (cm)" % (c_len),
         "Sai vì $AB$ gồm $2$ đoạn độ dài $a$ và $1$ đoạn độ dài $%s$, tức là $2a + %s$ (cm)." % (c_len, c_len))
    ]
    list_th = [
        ("\\True Biểu thức tính diện tích hình chữ nhật $ABCD$ theo $a$ là $a \\cdot (2a + %s)$ ($\\text{cm}^2$)" % (c_len),
         "Diện tích $ABCD$ bằng chiều dài nhân chiều rộng: $(2a + %s) \\cdot a = a \\cdot (2a + %s)$ ($\\text{cm}^2$)." % (c_len, c_len)),
        ("Biểu thức tính diện tích hình chữ nhật $ABCD$ theo $a$ là $2a^2 + %s$ ($\\text{cm}^2$)" % (c_len),
         "Sai vì diện tích hình chữ nhật nhỏ bên phải là $%s \\cdot a$, nên tổng diện tích là $2a^2 + %sa$ ($\\text{cm}^2$)." % (c_len, c_len))
    ]
    list_vd = [
        ("\\True Khi $a = %s$ cm thì diện tích hình chữ nhật $ABCD$ bằng $%s$ $\\text{cm}^2$" % (a_val, s_true),
         "Thay $a = %s$ vào biểu thức: $%s \\cdot (2 \\cdot %s + %s) = %s \\cdot %s = %s$ ($\\text{cm}^2$)." % (a_val, a_val, a_val, c_len, a_val, 2 * a_val + c_len, s_true)),
        ("Khi $a = %s$ cm thì diện tích hình chữ nhật $ABCD$ bằng $%s$ $\\text{cm}^2$" % (a_val, 2 * (a_val ** 2) + c_len),
         "Sai vì thay $a = %s$ vào $a(2a + %s)$ ta được $%s$ $\\text{cm}^2$." % (a_val, c_len, s_true))
    ]
    list_vdc = [
        ("\\True Khi $a = %s$ cm thì chu vi hình chữ nhật $ABCD$ bằng $%s$ cm" % (a_val, perim),
         "Khi $a = %s$, chiều rộng là $%s$ cm, chiều dài là $%s$ cm, chu vi là $2 \\cdot (%s + %s) = %s$ cm." % (a_val, a_val, 2 * a_val + c_len, a_val, 2 * a_val + c_len, perim)),
        ("Khi $a = %s$ cm thì chu vi hình chữ nhật $ABCD$ bằng $%s$ cm" % (a_val, perim + 4),
         "Sai vì chu vi là $2 \\cdot (3 \\cdot %s + %s) = %s$ cm." % (a_val, c_len, perim))
    ]
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        c_nb = random.choice(list_nb)
        c_th = random.choice(list_th)
        c_vd = random.choice(list_vd)
        c_vdc = random.choice(list_vdc)
        answers = [c_nb[0], c_th[0], c_vd[0], c_vdc[0]]
        if 1 <= count_true_answers(answers) <= 3:
            break

    solutions = [c_nb[1], c_th[1], c_vd[1], c_vdc[1]]
    combined = list(zip(answers, solutions))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(shuffled_answers[0]) + '}\n'
        '{' + str(shuffled_answers[1]) + '}\n'
        '{' + str(shuffled_answers[2]) + '}\n'
        '{' + str(shuffled_answers[3]) + '}\n'
        '\\loigiai{ \n'
        '\\begin{enumEX}[a)]{1} \n'
        '\\item ' + str(shuffled_solutions[0]) + '\n'
        '\\item ' + str(shuffled_solutions[1]) + '\n'
        '\\item ' + str(shuffled_solutions[2]) + '\n'
        '\\item ' + str(shuffled_solutions[3]) + '\n'
        '\\end{enumEX}} \n'
        '\\end{ex}\n \\end{minipage}\n\n'
    )
    return content
