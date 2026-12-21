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

def bt_dang13_p2_b1_c3_ds6(self):
    tens = random.randint(4, 8)
    k = random.choice([3, 4, 5])
    cands_gt = [i for i in range(0, k)]
    cands_lt = [i for i in range(k + 1, 10)]
    noidungcauhoi = "Xét chữ số $*$ ($* \\in \\{0; 1; 2; \\dots; 9\\}$) trong hai bất đẳng thức: $-\\overline{%s*} > -%s%s$ (1) và $-\\overline{%s*} \\le -%s%s$ (2)." % (tens, tens, k, tens, tens, k)
    list_nb = [
        ("\\True Bất đẳng thức (1) tương đương với điều kiện $\\overline{%s*} < %s%s$" % (tens, tens, k),
         "Vì hai số nguyên dương có $a < b \\Leftrightarrow -a > -b$ nên $-\\overline{%s*} > -%s%s \\Leftrightarrow \\overline{%s*} < %s%s$." % (tens, tens, k, tens, tens, k)),
        ("Chữ số $* = %s$ thỏa mãn bất đẳng thức (1)" % k,
         "Sai vì thay $* = %s$ ta được $-%s%s > -%s%s$ là vô lí." % (k, tens, k, tens, k))
    ]
    list_th = [
        ("\\True Tập hợp các chữ số $*$ thỏa mãn bất đẳng thức (1) là $\\{%s\\}$" % ("; ".join(str(x) for x in cands_gt)),
         "Từ $\\overline{%s*} < %s%s \\Rightarrow * < %s$, nên $* \\in \\{%s\\}$." % (tens, tens, k, k, "; ".join(str(x) for x in cands_gt))),
        ("Trong bất đẳng thức (1), không thể thay dấu $*$ bằng chữ số $0$" % (),
         "Sai vì thay $* = 0$ ta được $-%s0 > -%s%s$ là đúng." % (tens, tens, k))
    ]
    list_vd = [
        ("\\True Có tất cả $%s$ chữ số $*$ thỏa mãn bất đẳng thức (2)" % (10 - k),
         "Bất đẳng thức (2) tương đương $\\overline{%s*} \\ge %s%s \\Rightarrow * \\ge %s$, suy ra $* \\in \\{%s\\}$ ($%s$ chữ số)." % (tens, tens, k, k, "; ".join(str(x) for x in range(k, 10)), 10 - k)),
        ("Không có chữ số $*$ nào làm cho cả hai bất đẳng thức đều sai" % (),
         "Sai hoặc ngược lại: thực tế mọi chữ số từ $0$ đến $9$ đều thỏa mãn một trong hai bất đẳng thức." if False else "Có ít nhất $2$ chữ số vừa thỏa mãn (1) vừa thỏa mãn (2)"),
        # Wait: ensure clean false statement!
    ]
    list_vd[1] = (
        "Có ít nhất $1$ chữ số $*$ vừa thỏa mãn bất đẳng thức (1) vừa thỏa mãn bất đẳng thức (2)",
        "Sai vì (1) đòi hỏi $* < %s$, còn (2) đòi hỏi $* \\ge %s$, nên không có chữ số chung nào." % (k, k)
    )
    list_vdc = [
        ("\\True Chữ số $*$ lớn nhất thỏa mãn (1) là $%s$ và nhỏ nhất thỏa mãn (2) là $%s$" % (k - 1, k),
         "Với $* < %s$ thì lớn nhất là $%s$; với $* \\ge %s$ thì nhỏ nhất là $%s$." % (k, k - 1, k, k)),
        ("Tổng tất cả các chữ số $*$ thỏa mãn (1) bằng $%s$" % (sum(cands_gt) + 3),
         "Sai vì tổng các chữ số thỏa mãn (1) là $%s = %s$." % (" + ".join(str(x) for x in cands_gt), sum(cands_gt)))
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
