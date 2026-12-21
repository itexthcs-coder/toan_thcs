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

def bt_dang9_p2_b3_c2_ds6(self):
    # Examine \overline{t*} for prime / composite
    pool = [
        (3, [1, 7], 31, 35, 39),
        (5, [3, 9], 53, 55, 57),
        (6, [1, 7], 61, 65, 69),
        (2, [3, 9], 23, 25, 27),
    ]
    tens, p_units, p_ex, c5_ex, c3_ex = random.choice(pool)
    c_units = [d for d in range(10) if d not in p_units]
    noidungcauhoi = "Xét các số tự nhiên có hai chữ số dạng $n = \\overline{%s*}$, với $*$ là chữ số tận cùng." % (tens)
    list_nb = [
        ("\\True Với $* \\in \\{0; 2; 4; 6; 8\\}$, số $n$ luôn là hợp số" ,
         "Các số có dạng $\\overline{%s*}$ đều lớn hơn $2$; khi tận cùng chẵn thì chia hết cho $2$ nên đều là hợp số." % (tens)),
        ("Với $* = 5$, số $%s$ là số nguyên tố" % (c5_ex),
         "Sai vì $%s$ chia hết cho $5$ ($%s > 5$) nên là hợp số." % (c5_ex, c5_ex))
    ]
    list_th = [
        ("\\True Số $%s$ là hợp số vì chia hết cho $3$" % (c3_ex),
         "Số $%s$ có tổng chữ số bằng $%s \\vdots 3$ và $%s > 3$ nên là hợp số." % (c3_ex, sum(int(c) for c in str(c3_ex)), c3_ex)),
        ("Có đúng $4$ giá trị của $*$ để $\\overline{%s*}$ là số nguyên tố" % (tens),
         "Sai vì trong hàng $%s0$ đến $%s9$ chỉ có $2$ số nguyên tố là $%s$, nên chỉ có $2$ giá trị của $*$." % (tens, tens, "; ".join(str(tens * 10 + u) for u in p_units)))
    ]
    list_vd = [
        ("\\True Tập hợp các chữ số $*$ để $\\overline{%s*}$ là số nguyên tố là $\\{%s\\}$" % (tens, "; ".join(str(u) for u in p_units)),
         "Kiểm tra các số lẻ không chia hết cho $5$ trong khoảng $%s0..%s9$, ta được hai số nguyên tố là $%s$, ứng với $* \\in \\{%s\\}$." % (tens, tens, "; ".join(str(tens * 10 + u) for u in p_units), "; ".join(str(u) for u in p_units))),
        ("Số $%s$ không phải là số nguyên tố" % (p_ex),
         "Sai vì $%s$ chỉ có hai ước là $1$ và $%s$ nên $%s$ là số nguyên tố." % (p_ex, p_ex, p_ex))
    ]
    list_vdc = [
        ("\\True Có tất cả $%s$ giá trị của $*$ để $\\overline{%s*}$ là hợp số" % (len(c_units), tens),
         "Trong $10$ chữ số từ $0$ đến $9$, có $2$ giá trị cho số nguyên tố nên $10 - 2 = %s$ giá trị còn lại ($\\%s\\}$) cho hợp số." % (len(c_units), "{%s}" % ("; ".join(str(u) for u in c_units)))),
        ("Trong các số có dạng $\\overline{%s*}$, số lượng số nguyên tố nhiều hơn số lượng hợp số" % (tens),
         "Sai vì chỉ có $2$ số nguyên tố nhưng có tới $8$ hợp số.")
    ]
    # Clean literal brace typo in list_vdc explanation above!
    list_vdc[0] = (
        "\\True Có tất cả $%s$ giá trị của $*$ để $\\overline{%s*}$ là hợp số" % (len(c_units), tens),
        "Trong $10$ chữ số từ $0$ đến $9$, có $2$ giá trị cho số nguyên tố nên $10 - 2 = %s$ giá trị còn lại là $\\{%s\\}$ đều cho hợp số." % (len(c_units), "; ".join(str(u) for u in c_units))
    )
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
