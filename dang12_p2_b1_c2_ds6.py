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

def bt_dang12_p2_b1_c2_ds6(self):
    m = random.choice([4, 5, 6, 7])
    a = m * random.randint(2, 6)
    b_div = m * random.randint(3, 8)
    b_not = m * random.randint(3, 8) + random.randint(1, m - 1)
    x_sample = random.randint(3, 11)
    while x_sample % m == 0:
        x_sample += 1

    noidungcauhoi = "Cho biểu thức chứa số tự nhiên $x$: $P(x) = %s \\cdot x + %s$ và $Q(x) = %s \\cdot x + %s$." % (a, b_div, a, b_not)
    list_nb = [
        ("\\True Với mọi số tự nhiên $x$, tích $%s \\cdot x$ luôn chia hết cho $%s$" % (a, m),
         "Vì $%s \\vdots %s$ nên tích $%s \\cdot x$ luôn có thừa số $%s$ chia hết cho $%s$, suy ra $(%s \\cdot x) \\vdots %s$ với mọi $x \\in \\mathbb{N}$." % (a, m, a, a, m, a, m)),
        ("Tích $%s \\cdot x$ chỉ chia hết cho $%s$ khi $x$ chia hết cho $%s$" % (a, m, m),
         "Sai vì $%s \\vdots %s$ rồi nên $%s \\cdot x$ luôn chia hết cho $%s$ với mọi $x \\in \\mathbb{N}$." % (a, m, a, m))
    ]
    list_th = [
        ("\\True Với mọi $x \\in \\mathbb{N}$, biểu thức $P(x) = %s \\cdot x + %s$ luôn chia hết cho $%s$" % (a, b_div, m),
         "Vì $(%s \\cdot x) \\vdots %s$ và $%s \\vdots %s$ nên theo Tính chất $1$, $P(x) \\vdots %s$ với mọi $x \\in \\mathbb{N}$." % (a, m, b_div, m, m)),
        ("Khi $x = %s$ thì $P(x)$ không chia hết cho $%s$" % (x_sample, m),
         "Sai vì $P(x) \\vdots %s$ với mọi $x \\in \\mathbb{N}$, kể cả $x = %s$." % (m, x_sample))
    ]
    list_vd = [
        ("\\True Với mọi $x \\in \\mathbb{N}$, biểu thức $Q(x) = %s \\cdot x + %s$ không chia hết cho $%s$" % (a, b_not, m),
         "Vì $(%s \\cdot x) \\vdots %s$ với mọi $x$ nhưng $%s \\not\\vdots %s$ nên theo Tính chất $2$, $Q(x) \\not\\vdots %s$ với mọi $x \\in \\mathbb{N}$." % (a, m, b_not, m, m)),
        ("Có thể chọn $x = %s$ để biểu thức $Q(x)$ chia hết cho $%s$" % (m, m),
         "Sai vì khi $x = %s$, số hạng $%s \\cdot %s$ vẫn chia hết cho $%s$, còn $%s \\not\\vdots %s$ nên $Q(%s) \\not\\vdots %s$." % (m, a, m, m, b_not, m, m, m))
    ]
    list_vdc = [
        ("\\True Tổng $P(x) + Q(x)$ không chia hết cho $%s$ với mọi $x \\in \\mathbb{N}$" % (m),
         "Vì $P(x) \\vdots %s$ và $Q(x) \\not\\vdots %s$ nên $(P(x) + Q(x)) \\not\\vdots %s$ với mọi $x \\in \\mathbb{N}$." % (m, m, m)),
        ("Tích $P(x) \\cdot Q(x)$ không chia hết cho $%s$ với $x = %s$" % (m, x_sample),
         "Sai vì $P(x) \\vdots %s$ nên tích $P(x) \\cdot Q(x)$ luôn chia hết cho $%s$." % (m, m))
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
