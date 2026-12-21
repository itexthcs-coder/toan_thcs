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

def bt_dang1_p2_b7_c1_ds6(self):
    a1 = random.randint(12, 35)
    b1 = random.randint(4, 10)
    c1 = random.randint(2, 9)
    a2 = random.randint(2, 8)
    b2 = random.randint(2, 5)
    c2 = random.randint(2, 4)
    q3 = random.randint(3, 12)
    b3 = random.randint(2, 8)
    a3 = q3 * b3
    c3 = random.randint(2, 7)
    d4 = random.randint(3, 10)
    e4 = random.randint(2, 6)
    f4 = random.randint(1, 5)

    noidungcauhoi = (
        "Xét thứ tự thực hiện các phép tính đối với các biểu thức không có dấu ngoặc sau: "
        "$A = %s - %s + %s$; $B = %s + %s \\cdot %s^2$; $C = %s : %s \\cdot %s$; $D = %s + %s - %s$."
        % (a1, b1, c1, a2, b2, c2, a3, b3, c3, d4, e4, f4)
    )
    list_nb = [
        ("\\True Trong biểu thức $A$, ta thực hiện phép trừ $%s - %s$ trước rồi mới cộng với $%s$" % (a1, b1, c1),
         "Biểu thức $A = %s - %s + %s$ chỉ có phép trừ và cộng nên thực hiện từ trái sang phải, tức là trừ trước rồi mới cộng." % (a1, b1, c1)),
        ("Trong biểu thức $A$, ta phải thực hiện phép cộng $%s + %s$ trước rồi lấy $%s$ trừ đi kết quả" % (b1, c1, a1),
         "Sai vì biểu thức chỉ có cộng và trừ phải thực hiện từ trái sang phải: $(%s - %s) + %s = %s$, không phải $%s - (%s + %s)$." % (a1, b1, c1, a1 - b1 + c1, a1, b1, c1))
    ]
    list_th = [
        ("\\True Trong biểu thức $B$, phép nâng lên lũy thừa $%s^2$ được thực hiện đầu tiên" % (c2),
         "Biểu thức $B$ không có ngoặc và có chứa lũy thừa nên thứ tự đúng là: Lũy thừa $\\to$ Nhân $\\to$ Cộng, tức tính $%s^2$ đầu tiên." % (c2)),
        ("Trong biểu thức $B$, ta thực hiện phép nhân $%s \\cdot %s$ trước rồi mới nâng lên lũy thừa bậc $2$" % (b2, c2),
         "Sai vì trong biểu thức không có ngoặc, phép nâng lên lũy thừa có thứ tự ưu tiên cao hơn phép nhân.")
    ]
    list_vd = [
        ("\\True Biểu thức $C$ có giá trị bằng $%s$" % (q3 * c3),
         "Biểu thức $C$ chỉ có chia và nhân nên thực hiện từ trái sang phải: $%s : %s \\cdot %s = %s \\cdot %s = %s$." % (a3, b3, c3, q3, c3, q3 * c3)),
        ("Trong biểu thức $C$, ta thực hiện phép nhân $%s \\cdot %s$ trước rồi mới lấy $%s$ chia cho tích đó" % (b3, c3, a3),
         "Sai vì biểu thức chỉ có chia và nhân thì thực hiện từ trái sang phải: thực hiện $%s : %s = %s$ trước, rồi nhân $%s$." % (a3, b3, q3, c3))
    ]
    list_vdc = [
        ("\\True Giá trị của $D$ lớn hơn $0$ và nhỏ hơn giá trị của $B$" if (d4 + e4 - f4 < a2 + b2 * (c2 ** 2)) else "\\True Giá trị của $B$ bằng $%s$" % (a2 + b2 * (c2 ** 2)),
         "Ta có $D = %s$, $B = %s + %s \\cdot %s = %s$ nên khẳng định đúng." % (d4 + e4 - f4, a2, b2, c2 ** 2, a2 + b2 * (c2 ** 2))),
        ("Tổng giá trị hai biểu thức $A$ và $D$ bằng $%s$" % (a1 - b1 + c1 + d4 + e4 - f4 + 5),
         "Sai vì $A = %s$ và $D = %s$ nên $A + D = %s \\neq %s$." % (a1 - b1 + c1, d4 + e4 - f4, a1 - b1 + c1 + d4 + e4 - f4, a1 - b1 + c1 + d4 + e4 - f4 + 5))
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
