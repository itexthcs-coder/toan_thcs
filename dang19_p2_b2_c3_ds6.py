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

def bt_dang19_p2_b2_c3_ds6(self):
    p1 = random.choice([5, 7, 9, 12])
    l1 = random.choice([2, 3, 4])
    p2 = random.choice([4, 6])
    l2 = random.choice([8, 9, 11])
    res1 = p1 - l1
    res2 = p2 - l2
    total = res1 + res2
    noidungcauhoi = "Một cửa hàng bán lẻ thống kê kết quả kinh doanh trong hai tháng: Tháng 1 nửa đầu lãi $%s$ triệu đồng, nửa sau lỗ $%s$ triệu đồng; Tháng 2 nửa đầu lãi $%s$ triệu đồng, nửa sau lỗ $%s$ triệu đồng." % (p1, l1, p2, l2)
    list_nb = [
        ("\\True Trong Tháng 1, cửa hàng lãi tất cả là $%s$ triệu đồng" % res1,
         "Hiệu số tiền lãi và lỗ trong Tháng 1 là $%s - %s = %s + (-%s) = %s$ (triệu đồng)." % (p1, l1, p1, l1, res1)),
        ("Số tiền lỗ $%s$ triệu đồng được biểu thị bằng số nguyên dương $+%s$" % (l2, l2),
         "Sai vì tiền lỗ biểu thị bằng số nguyên âm $-%s$, tiền lãi biểu thị bằng số nguyên dương." % l2)
    ]
    list_th = [
        ("\\True Trong Tháng 2, biểu thức cộng số nguyên tính kết quả kinh doanh là $%s + (-%s) = %s$ (triệu đồng)" % (p2, l2, res2),
         "Lãi $%s$ triệu và lỗ $%s$ triệu cho tổng $%s + (-%s) = %s$ (triệu đồng)." % (p2, l2, p2, l2, res2)),
        ("Tổng kết Tháng 2 cửa hàng vẫn có lãi $%s$ triệu đồng" % (-res2),
         "Sai vì kết quả là $%s < 0$, tức là Tháng 2 bị lỗ $%s$ triệu đồng." % (res2, -res2))
    ]
    list_vd = [
        ("\\True Tổng kết cả hai tháng, cửa hàng bị %s $%s$ triệu đồng" % ("lỗ" if total < 0 else "lãi", abs(total)),
         "Cộng kết quả hai tháng: $%s + (%s) = %s$ (triệu đồng)." % (res1, res2, total)) if total != 0 else (
             "\\True Tổng kết cả hai tháng, cửa hàng hòa vốn ($0$ triệu đồng)",
             "Cộng kết quả hai tháng: $%s + (%s) = 0$ (triệu đồng)." % (res1, res2)
         ),
        ("Kết quả kinh doanh Tháng 2 cao hơn Tháng 1" % (),
         "Sai vì $%s < %s$ nên Tháng 1 tốt hơn Tháng 2." % (res2, res1))
    ]
    list_vdc = [
        ("\\True Độ chênh lệch lợi nhuận giữa Tháng 1 và Tháng 2 là $%s$ triệu đồng" % (res1 - res2),
         "Hiệu lợi nhuận giữa Tháng 1 và Tháng 2 là $%s - (%s) = %s + %s = %s$ (triệu đồng)." % (res1, res2, res1, -res2, res1 - res2)),
        ("Tổng số tiền lãi gộp trước khi trừ lỗ của cả hai tháng bằng $%s$ triệu đồng" % (p1 + p2 - 2),
         "Sai vì tổng số tiền lãi gộp là $%s + %s = %s$ (triệu đồng)." % (p1, p2, p1 + p2))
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
