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

def bt_dang20_p4_b1_c3_ds6(self):
    y_euclid = random.choice([325, 287])
    y_archimedes = 287 if y_euclid == 325 else 212
    y_ad = random.choice([220, 476, 540])
    d_can = -random.choice([2, 3])
    d_vien = random.choice([1, 2])
    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[->, line width=1pt] (-5,0)--(5,0);\n"
        "\\draw[line width=1pt] (0,0.15)--(0,-0.15);\n"
        "\\fill (0,0) circle (1.8pt) node[below=4pt] {$0$ (Mốc Công nguyên)};\n"
        "\\fill (-3.2,0) circle (2pt) node[above=4pt] {$-%s$} node[below=4pt] {TCN};\n"
        "\\fill (2.6,0) circle (2pt) node[above=4pt] {$%s$} node[below=4pt] {SCN};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
    ) % (y_euclid, y_ad)
    noidungcauhoi = (
        "Trong lịch sử và đời sống, số âm và số dương giúp biểu diễn các đại lượng đối lập.\n" + tikz +
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Nhà toán học Euclid sinh khoảng năm $%s$ trước Công nguyên (viết là năm $-%s$), một sự kiện lịch sử khác diễn ra vào năm $%s$ sau Công nguyên (viết là năm $%s$). Hỏi sự kiện năm $-%s$ xảy ra trước sự kiện năm $%s$ bao nhiêu năm (tính trên trục số nguyên)?\n"
        "\\item Giải thích ý nghĩa số đo kính của bạn Hoa ghi $%s$ dioptre và kính của ông bạn Hoa ghi $+%s$ dioptre; sau đó cho biết kính nào dành cho người bị cận thị.\n"
        "\\end{enumEX}"
        % (y_euclid, y_euclid, y_ad, y_ad, y_euclid, y_ad, d_can, d_vien)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Khoảng cách thời gian từ năm $-%s$ đến mốc $0$ là $%s$ năm, từ mốc $0$ đến năm $%s$ là $%s$ năm.\\\\"
        "Vậy sự kiện năm $-%s$ xảy ra trước năm $%s$ là $%s + %s = %s$ (năm).\n"
        "\\item Số âm biểu thị độ cận thị, số dương biểu thị độ viễn thị. Do đó kính $%s$ dioptre là kính cận $%s$ độ, còn kính $+%s$ dioptre là kính viễn $%s$ độ.\\\\"
        "Kính dành cho người cận thị là kính $%s$ dioptre.\n"
        "\\end{enumEX}"
        % (y_euclid, y_euclid, y_ad, y_ad, y_euclid, y_ad, y_euclid, y_ad, y_euclid + y_ad,
           d_can, -d_can, d_vien, d_vien, d_can)
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
