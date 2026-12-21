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

def bt_dang19_p2_b1_c3_ds6(self):
    y_bc = random.choice([202, 287, 325])
    y_ad = random.choice([220, 476, 938])
    d_can = -random.choice([1, 2, 3])
    d_vien = random.choice([1, 2])
    noidungcauhoi = "Trong đời sống và lịch sử, người ta dùng số nguyên âm và số nguyên dương để biểu thị các đại lượng ngược hướng nhau. Xét các thông tin: Nhà toán học Euclid sinh khoảng năm $%s$ trước Công nguyên; một nhà sử học mất năm $%s$ (sau Công nguyên); kính của bạn Lan ghi $%s$ dioptre và kính của ông Lan ghi $+%s$ dioptre." % (y_bc, y_ad, d_can, d_vien)
    list_nb = [
        ("\\True Năm $%s$ trước Công nguyên được viết bằng số nguyên âm là năm $-%s$" % (y_bc, y_bc),
         "Quy ước năm Công nguyên là mốc $0$, các năm trước Công nguyên viết bằng số nguyên âm nên năm $%s$ TCN là năm $-%s$." % (y_bc, y_bc)),
        ("Năm $%s$ sau Công nguyên cũng được viết bằng số nguyên âm" % y_ad,
         "Sai vì các năm sau Công nguyên được biểu diễn bằng số nguyên dương ($+%s$ hay $%s$)." % (y_ad, y_ad))
    ]
    list_th = [
        ("\\True Kính $%s$ dioptre là kính cận thị, còn kính $+%s$ dioptre là kính viễn thị" % (d_can, d_vien),
         "Theo quy ước, số âm biểu thị độ cận thị, số dương biểu thị độ viễn thị."),
        ("Vì $-%s < %s$ nên năm $%s$ TCN xảy ra sau năm $%s$ sau Công nguyên" % (y_bc, y_ad, y_bc, y_ad),
         "Sai vì $-%s < %s$ nên năm $-%s$ xảy ra trước năm $%s$." % (y_bc, y_ad, y_bc, y_ad))
    ]
    list_vd = [
        ("\\True Khoảng cách thời gian từ năm $-%s$ đến năm $%s$ là $%s$ năm" % (y_bc, y_ad, y_bc + y_ad),
         "Từ năm $-%s$ đến mốc năm Công nguyên có $%s$ năm, từ đó đến năm $%s$ có thêm $%s$ năm, tổng cộng $%s + %s = %s$ năm." % (y_bc, y_bc, y_ad, y_ad, y_bc, y_ad, y_bc + y_ad)),
        ("Một người bị cận thị nặng hơn nếu số đi-ốp trên kính chuyển từ $-2$ sang $-1$" % (),
         "Sai vì $-2$ đi-ốp (tức cận $2$ độ) nặng hơn $-1$ đi-ốp (tức cận $1$ độ)." % ())
    ]
    list_vdc = [
        ("\\True Nếu số đo kính của bạn Minh là $-3$ dioptre và bạn Hà là $-2$ dioptre thì số nguyên $-3 < -2$" % (),
         "So sánh hai số nguyên âm: vì $3 > 2$ nên $-3 < -2$."),
        ("Theo quy ước số âm, một số tiền lỗ $500\\,000$ đồng được viết là $+500\\,000$ đồng" % (),
         "Sai vì số tiền lãi mới biểu thị bằng số dương, còn số tiền lỗ biểu thị bằng số âm ($-500\\,000$ đồng).")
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
