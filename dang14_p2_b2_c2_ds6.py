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

def bt_dang14_p2_b2_c2_ds6(self):
    a = random.randint(3, 8)
    b = random.randint(2, 7)
    p = random.randint(12, 35)
    # Construct A = 2 * 5 * p + m where m is multiple of 3 or 9 or 5
    # Example: A = 2 * 5 * p + 15 -> div by 5 (both terms div by 5), not div by 2 (10p div 2, 15 not div 2), div by 3 if p*10 + 15 div 3? Only if 10p div 3!
    # Pick p divisible by 3!
    p = 3 * random.randint(4, 11)
    q = 9 * random.randint(2, 6)
    r = random.choice([18, 27, 45])
    # Better: M = 10 * p + 15 and N = 9 * a + 18
    # Actually let M = 2 * 5 * p + 15 (not div 2, div 5, div 3) since 10p = 10*3*k div 3 and 15 div 3!
    m1 = 15
    valM = 10 * p + m1
    n2 = 18
    valN = 9 * q + n2

    noidungcauhoi = "Cho hai biểu thức $M = 2 \\cdot 5 \\cdot %s + %s$ và $N = 9 \\cdot %s + %s$." % (p, m1, q, n2)
    list_nb = [
        ("\\True Biểu thức $M$ chia hết cho $5$",
         "Vì $(2 \\cdot 5 \\cdot %s) = (10 \\cdot %s) \\vdots 5$ và $%s \\vdots 5$ nên $M \\vdots 5$." % (p, p, m1)),
        ("Biểu thức $M$ chia hết cho $2$",
         "Sai vì $(2 \\cdot 5 \\cdot %s) \\vdots 2$ nhưng $%s \\not\\vdots 2$ nên $M \\not\\vdots 2$." % (p, m1))
    ]
    list_th = [
        ("\\True Biểu thức $M$ chia hết cho $3$",
         "Vì $%s \\vdots 3$ nên $(2 \\cdot 5 \\cdot %s) \\vdots 3$; đồng thời $%s \\vdots 3$ nên $M \\vdots 3$." % (p, p, m1)),
        ("Biểu thức $N$ không chia hết cho $9$",
         "Sai vì $(9 \\cdot %s) \\vdots 9$ và $%s \\vdots 9$ nên $N \\vdots 9$." % (q, n2))
    ]
    list_vd = [
        ("\\True Biểu thức $N$ chia hết cho cả $3$ và $9$",
         "Vì $N = 9 \\cdot %s + %s$ có cả hai số hạng đều chia hết cho $9$ nên $N \\vdots 9$, suy ra $N$ cũng chia hết cho $3$." % (q, n2)),
        ("Biểu thức $M$ chia hết cho $9$",
         "Sai vì $M = %s$ có tổng các chữ số bằng $%s \\not\\vdots 9$." % (valM, sum(int(c) for c in str(valM))))
    ]
    list_vdc = [
        ("\\True Tổng $M + N$ chia hết cho $3$ nhưng không chia hết cho $9$",
         "Vì $M \\vdots 3$ và $N \\vdots 3$ nên $(M + N) \\vdots 3$; nhưng $M \\not\\vdots 9$ và $N \\vdots 9$ nên $(M + N) \\not\\vdots 9$." ),
        ("Tổng $M + N$ chia hết cho $5$",
         "Sai vì $M \\vdots 5$ còn $N = %s$ có chữ số tận cùng là $%s \\not\\vdots 5$, nên $(M + N) \\not\\vdots 5$." % (valN, valN % 10))
    ]
    if valN % 5 == 0:
        # Ensure N not div by 5!
        q += 1
        valN = 9 * q + n2
        noidungcauhoi = "Cho hai biểu thức $M = 2 \\cdot 5 \\cdot %s + %s$ và $N = 9 \\cdot %s + %s$." % (p, m1, q, n2)
        list_th[1] = ("Biểu thức $N$ không chia hết cho $9$", "Sai vì $(9 \\cdot %s) \\vdots 9$ và $%s \\vdots 9$ nên $N \\vdots 9$." % (q, n2))
        list_vd[0] = ("\\True Biểu thức $N$ chia hết cho cả $3$ và $9$", "Vì $N = 9 \\cdot %s + %s$ có cả hai số hạng chia hết cho $9$ nên $N \\vdots 9$ và $N \\vdots 3$." % (q, n2))
        list_vdc[1] = ("Tổng $M + N$ chia hết cho $5$", "Sai vì $M \\vdots 5$ còn $N = %s$ tận cùng là $%s \\not\\vdots 5$." % (valN, valN % 10))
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
