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

def bt_dang12_p2_b7_c1_ds6(self):
    a = random.randint(10, 30)
    b = random.randint(2, 5)
    c = random.randint(8, 16)
    d = random.randint(2, 4)
    e = random.randint(2, 3)
    e2 = e ** 2
    while c <= d + e2:
        c += 5
    in_r = d + e2
    in_sq = c - in_r
    ans = a + b * in_sq
    expr = "%s + %s \\cdot [%s - (%s + %s^2)]" % (a, b, c, d, e)

    noidungcauhoi = (
        "Một học sinh tính giá trị biểu thức $A = %s$ theo các bước sau: \\\\ "
        "Bước 1: $A = %s + %s \\cdot [%s - (%s + %s)]$. \\\\ "
        "Bước 2: $A = %s + %s \\cdot (%s - %s)$. \\\\ "
        "Bước 3: $A = %s \\cdot %s$. \\\\ "
        "Bước 4: Kết luận $A = %s$."
        % (expr, a, b, c, d, e2, a, b, c, in_r, a + b, in_sq, (a + b) * in_sq)
    )
    list_nb = [
        ("\\True Bước 1 viết đúng quy tắc tính lũy thừa $%s^2 = %s$ trong ngoặc tròn" % (e, e2),
         "Bước 1 tính $%s^2 = %s$ trong ngoặc tròn đầu tiên là hoàn toàn đúng." % (e, e2)),
        ("Bước 1 đã làm sai vì phải lấy $%s + %s$ trước tiên" % (a, b),
         "Sai vì trong ngoặc tròn phải tính trước, và $%s$ đang nhân với ngoặc vuông." % (b))
    ]
    list_th = [
        ("\\True Bước 2 tính đúng giá trị trong ngoặc tròn $(%s + %s) = %s$" % (d, e2, in_r),
         "Ta có $%s + %s = %s$ nên Bước 2 đúng." % (d, e2, in_r)),
        ("Ở Bước 2, giá trị trong ngoặc tròn phải bằng $(%s + %s)^2 = %s$" % (d, e, (d + e) ** 2),
         "Sai vì chỉ có $%s$ được bình phương, không phải cả tổng $%s + %s$." % (e, d, e))
    ]
    list_vd = [
        ("\\True Bước 3 sai vì đã thực hiện phép cộng $%s + %s$ trước phép nhân" % (a, b),
         "Ở Bước 2 ta có $%s + %s \\cdot %s$, phải nhân $%s \\cdot %s = %s$ trước khi cộng với $%s$." % (a, b, in_sq, b, in_sq, b * in_sq, a)),
        ("Bước 3 là bước biến đổi đúng theo thứ tự thực hiện phép tính",
         "Sai vì ở Bước 3 học sinh đã cộng $%s + %s$ trước khi nhân với $%s$." % (a, b, in_sq))
    ]
    list_vdc = [
        ("\\True Giá trị đúng của biểu thức $A$ là $%s$" % (ans),
         "Tính đúng từ Bước 2: $A = %s + %s \\cdot %s = %s + %s = %s$." % (a, b, in_sq, a, b * in_sq, ans)),
        ("Kết quả đúng của biểu thức $A$ lớn hơn kết quả sai ở Bước 4",
         "Sai vì kết quả đúng là $%s < %s$." % (ans, (a + b) * in_sq))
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
