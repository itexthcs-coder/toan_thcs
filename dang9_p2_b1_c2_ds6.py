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

def bt_dang9_p2_b1_c2_ds6(self):
    m = random.choice([4, 5, 6, 7])
    r1 = random.randint(1, m - 1)
    r2 = m - r1
    x = m * random.randint(3, 7) + r1
    y = m * random.randint(2, 6) + r2
    z = m * random.randint(2, 6) + r1
    if x == z:
        z += m

    noidungcauhoi = "Xét ba số tự nhiên $x = %s$, $y = %s$ và $z = %s$ (đều không chia hết cho $%s$)." % (x, y, z, m)
    list_nb = [
        ("\\True Cả ba số $%s; %s; %s$ đều không chia hết cho $%s$" % (x, y, z, m),
         "Ta có $%s$ chia $%s$ dư $%s$; $%s$ chia $%s$ dư $%s$; $%s$ chia $%s$ dư $%s$ nên cả ba đều không chia hết cho $%s$." % (x, m, r1, y, m, r2, z, m, r1, m)),
        ("Tổng của hai số bất kì không chia hết cho $%s$ thì luôn không chia hết cho $%s$" % (m, m),
         "Sai, chẳng hạn $%s \\not\\vdots %s$ và $%s \\not\\vdots %s$ nhưng $%s + %s = %s \\vdots %s$." % (x, m, y, m, x, y, x + y, m))
    ]
    list_th = [
        ("\\True Tổng $x + y = %s + %s$ chia hết cho $%s$" % (x, y, m),
         "Ta có $x + y = %s + %s = %s = %s \\cdot %s$, chia hết cho $%s$." % (x, y, x + y, (x + y) // m, m, m)),
        ("Tổng $x + y$ không chia hết cho $%s$ vì $x \\not\\vdots %s$ và $y \\not\\vdots %s$" % (m, m, m),
         "Sai vì $%s + %s = %s \\vdots %s$." % (x, y, x + y, m))
    ]
    list_vd = [
        ("\\True Hiệu $|x - z|$ chia hết cho $%s$" % (m),
         "Vì $x$ và $z$ cùng có số dư là $%s$ khi chia cho $%s$ nên $|%s - %s| = %s \\vdots %s$." % (r1, m, x, z, abs(x - z), m)),
        ("Tổng $x + z$ chia hết cho $%s$" if (2 * r1) % m != 0 else "Tổng $x + z$ không chia hết cho $%s$" % (m),
         "Ta có $x + z = %s + %s = %s$, số dư khi chia cho $%s$ là $%s$." % (x, z, x + z, m, (x + z) % m))
    ]
    # Clean list_vd so no ambiguity when 2*r1 == m!
    if (2 * r1) % m != 0:
        list_vd = [
            ("\\True Hiệu $|x - z|$ chia hết cho $%s$" % (m),
             "Vì $x$ và $z$ có cùng số dư $%s$ khi chia cho $%s$ nên $|%s - %s| = %s \\vdots %s$." % (r1, m, x, z, abs(x - z), m)),
            ("Tổng $x + z$ chia hết cho $%s$" % (m),
             "Sai vì $x + z = %s$, chia cho $%s$ dư $%s \\neq 0$." % (x + z, m, (x + z) % m))
        ]
    else:
        list_vd = [
            ("\\True Hiệu $|x - z|$ chia hết cho $%s$" % (m),
             "Vì $x$ và $z$ có cùng số dư $%s$ khi chia cho $%s$ nên $|%s - %s| = %s \\vdots %s$." % (r1, m, x, z, abs(x - z), m)),
            ("Hiệu $|x - z|$ không chia hết cho $%s$" % (m),
             "Sai vì $|%s - %s| = %s \\vdots %s$." % (x, z, abs(x - z), m))
        ]

    prod_div = (x * y) % m == 0
    if not prod_div:
        list_vdc = [
            ("\\True Tổng $x + y + z$ không chia hết cho $%s$" % (m),
             "Vì $(x + y) \\vdots %s$ còn $z \\not\\vdots %s$ nên theo Tính chất $2$, $(x + y + z) \\not\\vdots %s$." % (m, m, m)),
            ("Tổng $x + y + z$ chia hết cho $%s$" % (m),
             "Sai vì $x + y = %s \\vdots %s$ nhưng $z = %s \\not\\vdots %s$ nên $(x + y + z) \\not\\vdots %s$." % (x + y, m, z, m, m))
        ]
    else:
        list_vdc = [
            ("\\True Tổng $x + y + z$ không chia hết cho $%s$" % (m),
             "Vì $(x + y) \\vdots %s$ còn $z \\not\\vdots %s$ nên $(x + y + z) \\not\\vdots %s$." % (m, m, m)),
            ("Tổng $x + y + z$ chia hết cho $%s$" % (m),
             "Sai vì $(x + y) \\vdots %s$ và $z \\not\\vdots %s$ nên $(x + y + z) \\not\\vdots %s$." % (m, m, m))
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
