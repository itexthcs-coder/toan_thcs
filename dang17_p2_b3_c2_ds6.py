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

def bt_dang17_p2_b3_c2_ds6(self):
    # Path through prime numbers in TikZ grid (similar to Thử thách nhỏ p.39)
    p1 = random.choice([5, 7, 11])
    p2 = random.choice([13, 19, 23])
    p3 = random.choice([29, 31, 37])
    p4 = random.choice([41, 43, 47])
    c1 = random.choice([21, 27, 35, 39])
    c2 = random.choice([51, 57, 63, 81])
    c3 = random.choice([102, 105, 111, 135])
    c4 = random.choice([2018, 2020, 1975])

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
        "\\node[fill=white, draw, line width=1pt, rectangle, minimum width=30pt, minimum height=18pt] at (5.4,0) {$%s$};\n"
        "\\node[above] at (0,2.05) {Bạn Hà};\n"
        "\\node[below] at (5.4,-0.45) {Rạp phim};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    ) % (p1, p2, c1, c4, c2, p3, p4, c3)
    # Wait: make path reach (5.4, 0) where p4 (prime!) is located -> put p4 at (5.4, 0) and c3 at (3.6, 0)? Wait then p3 at (1.8, 0) -> how to reach (5.4, 0)? Put p3 at (3.6, 0) and p2 at (1.8, 1.6) -> needs step down at 1.8!
    # So path: (0, 1.6)[p1] -> (1.8, 1.6)[p2] -> (1.8, 0)[p3] -> (3.6, 0)[p4] -> (5.4, 0)[2]!
    # That puts ALL prime cells on the exact connected path ending at Rạp phim (2)!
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
        "\\node[above] at (0,2.05) {Bạn Hà};\n"
        "\\node[below] at (5.4,-0.45) {Rạp phim};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    ) % (p1, p2, c1, c4, c2, p3, p4)

    noidungcauhoi = (
        "Bạn Hà xuất phát từ ô mang số $%s$ tìm đường đến Rạp chiếu phim ở ô mang số $2$ theo các cạnh nối trong sơ đồ sau, "
        "biết bạn Hà chỉ được bước qua các ô chứa số nguyên tố:\n%s"
        % (p1, tikz)
    )
    list_nb = [
        ("\\True Ô đích mang số $2$ là một số nguyên tố",
         "Số $2$ chỉ có hai ước là $1$ và $2$ nên là số nguyên tố (cũng là số nguyên tố chẵn duy nhất)."),
        ("Từ ô $%s$, bạn Hà có thể đi xuống ô $%s$ vì $%s$ là số nguyên tố" % (p1, c2, c2),
         "Sai vì $%s$ chia hết cho $3$ nên $%s$ là hợp số, không đi qua được." % (c2, c2))
    ]
    list_th = [
        ("\\True Các ô chứa hợp số trong sơ đồ trên gồm: $%s; %s; %s$" % (c1, c4, c2),
         "Ta có $%s \\vdots 3$, $%s \\vdots 2$ (hoặc $\\vdots 5$), $%s \\vdots 3$ nên cả ba ô đều chứa hợp số." % (c1, c4, c2)),
        ("Ô mang số $%s$ là ô chứa số nguyên tố" % (c1),
         "Sai vì $%s \\vdots 3$ nên $%s$ là hợp số." % (c1, c1))
    ]
    list_vd = [
        ("\\True Đường đi đúng giúp Hà đến Rạp chiếu phim là $%s \\to %s \\to %s \\to %s \\to 2$" % (p1, p2, p3, p4),
         "Cả $5$ số $%s; %s; %s; %s; 2$ đều là số nguyên tố và các ô nằm liền kề nhau nối tới đích." % (p1, p2, p3, p4)),
        ("Bạn Hà không có đường đi nào đến được Rạp chiếu phim",
         "Sai vì bạn Hà có đường đi hợp lệ là $%s \\to %s \\to %s \\to %s \\to 2$." % (p1, p2, p3, p4))
    ]
    list_vdc = [
        ("\\True Có đúng $5$ ô chứa số nguyên tố trong sơ đồ đã cho",
         "Các ô chứa số nguyên tố là $%s; %s; %s; %s; 2$ (gồm $5$ ô), $3$ ô còn lại chứa hợp số." % (p1, p2, p3, p4)),
        ("Tổng các số trên đường đi hợp lệ của bạn Hà là một số nguyên tố",
         "Sai vì $%s + %s + %s + %s + 2 = %s$ là số chẵn lớn hơn $2$ nên chắc chắn là hợp số." % (p1, p2, p3, p4, p1 + p2 + p3 + p4 + 2))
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
