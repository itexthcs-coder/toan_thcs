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

def bt_dang10_p2_b3_c2_ds6(self):
    # Composite sum / difference without full evaluation: e.g., A = 3*5*7 + 11*13*5, B = 2*3*5*7 + 1
    # Check primes! Wait: B = 2*3*5*7 + 1 = 211 (prime!) or 2*3*5 + 1 = 31 (prime!), 2*3*5*7 + 11 (221 = 13*17!)
    p = random.choice([3, 5, 7])
    a1, a2 = random.sample([2, 11, 13, 17, 19], 2)
    b1, b2 = random.sample([11, 13, 17, 19, 23], 2)
    while p in (a1, a2, b1, b2):
        p = 29
    # Keep p in {3, 5, 7} and avoid p from sample list: [11, 13, 17, 19, 23] never has 3, 5, 7!
    p = random.choice([3, 5, 7])
    a1, a2 = random.sample([11, 13, 17, 19, 23], 2)
    b1, b2 = random.sample([11, 13, 17, 19, 23], 2)
    c1, c2 = 2, 3 * 5  # B = 2*3*5 + 1 = 31 (prime!) or 2*3*5 + 7 = 37 (prime!)
    p_prime = random.choice([31, 37, 43])
    b_expr = "2 \\cdot 3 \\cdot 5 + 1" if p_prime == 31 else ("2 \\cdot 3 \\cdot 5 + 7" if p_prime == 37 else "2 \\cdot 3 \\cdot 7 + 1")

    noidungcauhoi = "Xét hai biểu thức $A = %s \\cdot %s \\cdot %s + %s \\cdot %s \\cdot %s$ và $B = %s$." % (a1, a2, p, b1, b2, p, b_expr)
    list_nb = [
        ("\\True Tích $%s \\cdot %s \\cdot %s$ chia hết cho $%s$" % (a1, a2, p, p),
         "Vì tích có chứa thừa số $%s$ nên chia hết cho $%s$." % (p, p)),
        ("Tích $%s \\cdot %s \\cdot %s$ là một số nguyên tố" % (a1, a2, p),
         "Sai vì tích này là kết quả nhân ba số nguyên tố lớn hơn $1$ nên có nhiều hơn hai ước, là hợp số.")
    ]
    list_th = [
        ("\\True Biểu thức $A$ chia hết cho $%s$ và lớn hơn $%s$, nên $A$ là hợp số" % (p, p),
         "Vì cả hai số hạng của $A$ đều có thừa số $%s$ nên $A \\vdots %s$; lại có $A > %s$ nên $A$ có ít nhất $3$ ước ($1; %s; A$), do đó $A$ là hợp số." % (p, p, p, p)),
        ("Biểu thức $A$ là một số nguyên tố vì được tạo thành từ tổng các tích của số nguyên tố",
         "Sai vì $A \\vdots %s$ và $A > %s$ nên $A$ là hợp số." % (p, p))
    ]
    list_vd = [
        ("\\True Giá trị của biểu thức $B$ là $%s$, đây là một số nguyên tố" % (p_prime),
         "Tính trực tiếp $B = %s$, chỉ có hai ước là $1$ và $%s$ nên $B$ là số nguyên tố." % (p_prime, p_prime)),
        ("Biểu thức $B$ chia hết cho $3$",
         "Sai vì số hạng đầu chia hết cho $3$ còn số hạng sau không chia hết cho $3$ (hoặc $B = %s \\not\\vdots 3$)." % (p_prime))
    ]
    list_vdc = [
        ("\\True Nếu thay dấu $+$ trong $A$ thành dấu $-$ và giữ giá trị dương thì hiệu thu được vẫn chia hết cho $%s$" % (p),
         "Vì cả hai số hạng đều chia hết cho $%s$ nên hiệu của chúng cũng chia hết cho $%s$." % (p, p)),
        ("Tổng $A + B$ chia hết cho $%s$" % (p) if p_prime % p != 0 else "Tổng $A + B$ chia hết cho $2$",
         "Ta có %s." % ("$A \\vdots %s$ nhưng $B = %s \\not\\vdots %s$ nên $(A + B) \\not\\vdots %s$" % (p, p_prime, p, p) if p_prime % p != 0 else "$A$ chẵn nhưng $B$ lẻ nên $A + B$ lẻ" ))
    ]
    if p_prime % p != 0:
        list_vdc[1] = (
            "Tổng $A + B$ chia hết cho $%s$" % (p),
            "Sai vì $A \\vdots %s$ còn $B = %s \\not\\vdots %s$ nên $(A + B) \\not\\vdots %s$." % (p, p_prime, p, p)
        )
    else:
        # Both a1*a2*p and b1*b2*p are odd (product of 3 odd primes), so A is EVEN! And B = p_prime is ODD -> A + B is ODD!
        list_vdc[1] = (
            "Tổng $A + B$ chia hết cho $2$",
            "Sai vì mỗi số hạng của $A$ là tích các số lẻ (nên lẻ), do đó $A$ là số chẵn; còn $B = %s$ là số lẻ, suy ra $A + B$ là số lẻ (không chia hết cho $2$)." % (p_prime)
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
