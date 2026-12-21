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

def bt_dang5_p2_b2_c2_ds6(self):
    a1 = 9 * random.randint(120, 260)
    b1 = 9 * random.randint(110, 240)
    a2 = 9 * random.randint(130, 280)
    b2 = 9 * random.randint(105, 190) + random.choice([3, 6])
    while a2 <= b2:
        a2 += 900

    sa1, sb1 = fmt_int_space(a1), fmt_int_space(b1)
    sa2, sb2 = fmt_int_space(a2), fmt_int_space(b2)
    noidungcauhoi = "Không thực hiện phép tính, xét hai biểu thức $M = %s + %s$ và $N = %s - %s$." % (sa1, sb1, sa2, sb2)
    list_nb = [
        ("\\True Biểu thức $M$ chia hết cho $9$",
         "Vì $%s$ (tổng chữ số $%s \\vdots 9$) và $%s$ (tổng chữ số $%s \\vdots 9$) đều chia hết cho $9$ nên $M \\vdots 9$." % (sa1, sum(int(c) for c in str(a1)), sb1, sum(int(c) for c in str(b1)))),
        ("Biểu thức $M$ không chia hết cho $3$",
         "Sai vì $M \\vdots 9$ nên $M$ cũng chia hết cho $3$." )
    ]
    list_th = [
        ("\\True Biểu thức $N$ chia hết cho $3$",
         "Vì $%s \\vdots 9 \\Rightarrow %s \\vdots 3$ và $%s$ có tổng chữ số bằng $%s \\vdots 3$, nên $N \\vdots 3$." % (sa2, sa2, sb2, sum(int(c) for c in str(b2)))),
        ("Biểu thức $N$ chia hết cho $9$",
         "Sai vì $%s \\vdots 9$ nhưng $%s \\not\\vdots 9$ nên $N \\not\\vdots 9$." % (sa2, sb2))
    ]
    list_vd = [
        ("\\True Biểu thức $N$ không chia hết cho $9$",
         "Vì $%s \\vdots 9$ còn $%s$ có tổng chữ số là $%s \\not\\vdots 9$ nên hiệu $N \\not\\vdots 9$." % (sa2, sb2, sum(int(c) for c in str(b2)))),
        ("Tổng $M + N$ chia hết cho $9$",
         "Sai vì $M \\vdots 9$ nhưng $N \\not\\vdots 9$ nên $(M + N) \\not\\vdots 9$.")
    ]
    list_vdc = [
        ("\\True Tổng $M + N$ chia hết cho $3$ nhưng không chia hết cho $9$",
         "Vì $M \\vdots 3$ và $N \\vdots 3$ nên $(M + N) \\vdots 3$; còn $M \\vdots 9$ và $N \\not\\vdots 9$ nên $(M + N) \\not\\vdots 9$." ),
        ("Hiệu $M - N$ chia hết cho $9$" if a1 + b1 >= a2 - b2 else "Tổng $M + 3$ chia hết cho $9$",
         "Sai vì $M \\vdots 9$ nên $M + 3$ không chia hết cho $9$ (hoặc hiệu không chia hết cho $9$)." )
    ]
    list_vdc[1] = (
        "Biểu thức $M + 3$ chia hết cho $9$",
        "Sai vì $M \\vdots 9$ còn $3 \\not\\vdots 9$ nên $(M + 3) \\not\\vdots 9$."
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
