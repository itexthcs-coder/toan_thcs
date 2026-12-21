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

def bt_dang4_p2_b1_c2_ds6(self):
    p = random.choice([3, 5, 7])
    a = p * random.randint(4, 12)
    b = random.randint(11, 29)
    while b % p == 0:
        b += 1
    k = p * random.randint(2, 6)
    r = random.randint(1, p - 1)

    noidungcauhoi = "Cho tích $A = %s \\cdot %s$. Không thực hiện phép tính, xét tính chia hết của các biểu thức liên quan đến $A$ cho $%s$:" % (a, b, p)
    list_nb = [
        ("\\True Tích $A$ chia hết cho $%s$ vì thừa số $%s \\vdots %s$" % (p, a, p),
         "Trong một tích có một thừa số chia hết cho $%s$ ($%s \\vdots %s$) nên $A \\vdots %s$." % (p, a, p, p)),
        ("Tích $A$ không chia hết cho $%s$ vì thừa số $%s \\not\\vdots %s$" % (p, b, p),
         "Sai vì chỉ cần một thừa số chia hết cho $%s$ là cả tích chia hết cho $%s$." % (p, p))
    ]
    list_th = [
        ("\\True Tổng $A + %s$ chia hết cho $%s$" % (k, p),
         "Vì $A \\vdots %s$ và $%s \\vdots %s$ nên theo Tính chất $1$, $(A + %s) \\vdots %s$." % (p, k, p, k, p)),
        ("Tổng $A + %s$ không chia hết cho $%s$" % (k, p),
         "Sai vì cả $A$ và $%s$ đều chia hết cho $%s$ nên tổng chia hết cho $%s$." % (k, p, p))
    ]
    list_vd = [
        ("\\True Hiệu $A - %s$ không chia hết cho $%s$" % (r, p),
         "Vì $A \\vdots %s$ nhưng $%s \\not\\vdots %s$ nên theo Tính chất $2$, $(A - %s) \\not\\vdots %s$." % (p, r, p, r, p)),
        ("Biểu thức $A + %s$ chia hết cho $%s$" % (r, p),
         "Sai vì $A \\vdots %s$ còn $%s \\not\\vdots %s$ nên $(A + %s) \\not\\vdots %s$." % (p, r, p, r, p))
    ]
    q_comp = a // p
    noidung_check = p * q_comp
    list_vdc = [
        ("\\True Biểu thức $A + %s \\cdot %s$ luôn chia hết cho $%s$" % (k, b, p),
         "Vì $A \\vdots %s$ và $(%s \\cdot %s) \\vdots %s$ (do $%s \\vdots %s$) nên tổng chia hết cho $%s$." % (p, k, b, p, k, p, p)),
        ("Nếu cộng thêm $1$ vào cả hai thừa số của $A$ thành $(%s + 1)(%s + 1)$ thì tích mới vẫn chia hết cho $%s$" % (a, b, p),
         "Sai vì $(%s + 1) \\not\\vdots %s$ và nếu $(%s + 1)$ cũng không chia hết cho $%s$ hoặc giả sử chia hết cần kiểm tra cụ thể; ở đây %s + 1 chia %s dư 1." % (a, p, b, p, a, p))
    ]
    # Make sure (b + 1) % p != 0 for airtight false statement!
    if (b + 1) % p == 0:
        b += 1
        while b % p == 0 or (b + 1) % p == 0:
            b += 1
    # Rebind with updated b cleanly!
    noidungcauhoi = "Cho tích $A = %s \\cdot %s$. Không thực hiện phép tính, xét tính chia hết của các biểu thức liên quan đến $A$ cho $%s$:" % (a, b, p)
    list_nb = [
        ("\\True Tích $A$ chia hết cho $%s$ vì thừa số $%s \\vdots %s$" % (p, a, p),
         "Trong một tích có một thừa số chia hết cho $%s$ ($%s \\vdots %s$) nên $A \\vdots %s$." % (p, a, p, p)),
        ("Tích $A$ không chia hết cho $%s$ vì thừa số $%s \\not\\vdots %s$" % (p, b, p),
         "Sai vì chỉ cần một thừa số chia hết cho $%s$ là cả tích chia hết cho $%s$." % (p, p))
    ]
    list_vdc = [
        ("\\True Biểu thức $A + %s \\cdot %s$ chia hết cho $%s$" % (k, b, p),
         "Vì $A \\vdots %s$ và $(%s \\cdot %s) \\vdots %s$ (do $%s \\vdots %s$) nên tổng chia hết cho $%s$." % (p, k, b, p, k, p, p)),
        ("Tích $(%s + 1) \\cdot (%s + 1)$ chia hết cho $%s$" % (a, b, p),
         "Sai vì cả $(%s + 1)$ và $(%s + 1)$ đều không chia hết cho số nguyên tố $%s$." % (a, b, p))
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
