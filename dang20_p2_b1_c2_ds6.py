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

def bt_dang20_p2_b1_c2_ds6(self):
    cap = random.choice([6, 8, 9])
    b1 = random.randint(5, 10)
    b2 = random.randint(4, 9)
    n1 = cap * b1
    n2 = cap * b2
    r = random.randint(2, cap - 1)
    n3 = cap * random.randint(3, 7) + r

    noidungcauhoi = "Một cửa hàng có $%s$ chai nước cam, $%s$ chai nước táo và $%s$ chai nước chanh. Nhân viên dùng các thùng giống nhau loại $%s$ chai để đóng gói riêng hoặc chung." % (n1, n2, n3, cap)
    list_nb = [
        ("\\True Số chai nước cam ($%s$ chai) đóng vừa khít vào $%s$ thùng loại $%s$ chai" % (n1, b1, cap),
         "Ta có $%s : %s = %s$ (chia hết) nên đóng vừa khít $%s$ thùng." % (n1, cap, b1, b1)),
        ("Số chai nước chanh ($%s$ chai) cũng đóng vừa khít vào các thùng loại $%s$ chai" % (n3, cap),
         "Sai vì $%s$ chia $%s$ dư $%s \\neq 0$ nên không đóng vừa khít." % (n3, cap, r))
    ]
    list_th = [
        ("\\True Nếu gộp chung nước cam và nước táo thì đóng vừa khít $%s$ thùng loại $%s$ chai" % (b1 + b2, cap),
         "Vì $%s \\vdots %s$ và $%s \\vdots %s$ nên $(%s + %s) \\vdots %s$, đóng được $%s + %s = %s$ thùng." % (n1, cap, n2, cap, n1, n2, cap, b1, b2, b1 + b2)),
        ("Tổng số chai nước cam và nước chanh chia hết cho $%s$" % (cap),
         "Sai vì $%s \\vdots %s$ còn $%s \\not\\vdots %s$ nên $(%s + %s) \\not\\vdots %s$." % (n1, cap, n3, cap, n1, n3, cap))
    ]
    list_vd = [
        ("\\True Nếu gộp cả ba loại nước vào đóng thùng loại $%s$ chai thì còn dư đúng $%s$ chai lẻ" % (cap, r),
         "Ta có $%s \\vdots %s$, $%s \\vdots %s$ và $%s$ chia $%s$ dư $%s$, nên tổng $3$ loại chia $%s$ cũng dư $%s$." % (n1, cap, n2, cap, n3, cap, r, cap, r)),
        ("Tổng số chai cả ba loại chia hết cho $%s$" % (cap),
         "Sai vì có đúng một loại là nước chanh ($%s$ chai) không chia hết cho $%s$, nên tổng không chia hết cho $%s$." % (n3, cap, cap))
    ]
    need = cap - r
    list_vdc = [
        ("\\True Cần nhập thêm ít nhất $%s$ chai nước chanh nữa để tổng số chai cả ba loại chia hết cho $%s$" % (need, cap),
         "Vì nước chanh chia $%s$ dư $%s$ nên cần thêm ít nhất $%s - %s = %s$ chai nữa để đóng vừa khít thêm $1$ thùng." % (cap, r, cap, r, need)),
        ("Nếu bớt đi $%s$ chai nước cam thì tổng số chai còn lại của ba loại chia hết cho $%s$" % (cap, cap),
         "Sai vì bớt đi $%s$ chai nước cam (là bội của $%s$) thì tổng vẫn còn dư $%s$ chai." % (cap, cap, r))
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
