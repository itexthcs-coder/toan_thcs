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

def bt_dang7_p2_b3_c2_ds6(self):
    m = random.randint(2, 5)
    n = random.randint(2, 5)
    p = random.randint(2, 4)
    q = random.randint(2, 4)
    eA2 = 2 * m
    eA3 = 2 * n
    eB3 = 2 * p + q
    eB5 = q

    noidungcauhoi = "Cho hai biểu thức $A = 4^{%s} \\cdot 9^{%s}$ và $B = 9^{%s} \\cdot 15^{%s}$." % (m, n, p, q)
    list_nb = [
        ("\\True Khi phân tích $A$ ra thừa số nguyên tố, ta có $4^{%s} = 2^{%s}$ và $9^{%s} = 3^{%s}$" % (m, eA2, n, eA3),
         "Vì $4 = 2^2$ và $9 = 3^2$ nên $4^{%s} = (2^2)^{%s} = 2^{%s}$ và $9^{%s} = (3^2)^{%s} = 3^{%s}$." % (m, m, eA2, n, n, eA3)),
        ("Kết quả phân tích $A$ ra thừa số nguyên tố là $A = 2^{%s} \\cdot 3^{%s}$" % (m, n),
         "Sai vì phải nâng số mũ lên gấp đôi: $A = 2^{%s} \\cdot 3^{%s}$." % (eA2, eA3))
    ]
    list_th = [
        ("\\True Biểu thức $A$ sau khi phân tích ra thừa số nguyên tố là $2^{%s} \\cdot 3^{%s}$" % (eA2, eA3),
         "Ta có $A = (2^2)^{%s} \\cdot (3^2)^{%s} = 2^{%s} \\cdot 3^{%s}$." % (m, n, eA2, eA3)),
        ("Biểu thức $B$ có hai thừa số nguyên tố là $9$ và $15$",
         "Sai vì $9$ và $15$ đều là hợp số, không phải thừa số nguyên tố.")
    ]
    list_vd = [
        ("\\True Biểu thức $B$ viết dưới dạng phân tích ra thừa số nguyên tố là $3^{%s} \\cdot 5^{%s}$" % (eB3, eB5),
         "Ta có $B = (3^2)^{%s} \\cdot (3 \\cdot 5)^{%s} = 3^{%s} \\cdot 3^{%s} \\cdot 5^{%s} = 3^{%s} \\cdot 5^{%s}$." % (p, q, 2 * p, q, q, eB3, eB5)),
        ("Trong phân tích nguyên tố của $B$, số mũ của thừa số $3$ là $%s$" % (2 * p),
         "Sai vì còn thêm $3^{%s}$ từ $15^{%s} = 3^{%s} \\cdot 5^{%s}$, nên tổng số mũ của $3$ là $%s$." % (q, q, q, q, eB3))
    ]
    list_vdc = [
        ("\\True Tích $A \\cdot B$ chỉ có đúng ba ước nguyên tố là $2; 3; 5$",
         "Ta có $A \\cdot B = 2^{%s} \\cdot 3^{%s} \\cdot 5^{%s}$, nên các ước nguyên tố gồm $2; 3; 5$." % (eA2, eA3 + eB3, eB5)),
        ("Tích $A \\cdot B$ không chia hết cho $10$",
         "Sai vì trong $A \\cdot B$ có cả thừa số $2$ và thừa số $5$ nên $(A \\cdot B) \\vdots 10$.")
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
