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

def bt_dang10_p2_b2_c2_ds6(self):
    a = random.randint(2, 9)
    b = random.randint(1, 9)
    c = random.randint(1, 9)
    num = a * 100 + b * 10 + c
    s = a + b + c
    while s % 9 == 0:
        c = (c % 9) + 1
        num = a * 100 + b * 10 + c
        s = a + b + c
    rem9 = s % 9
    rem3 = s % 3
    mult9 = a * 99 + b * 9

    noidungcauhoi = "Xét số tự nhiên $n = %s$ theo cách viết thành tổng các chữ số và một số chia hết cho $9$." % (num)
    list_nb = [
        ("\\True Ta viết được $%s = (%s + %s + %s) + (%s \\cdot 99 + %s \\cdot 9)$" % (num, a, b, c, a, b),
         "Vì $%s = %s \\cdot 100 + %s \\cdot 10 + %s = %s(99 + 1) + %s(9 + 1) + %s = (%s + %s + %s) + (%s \\cdot 99 + %s \\cdot 9)$." % (num, a, b, c, a, b, c, a, b, c, a, b)),
        ("Phần $%s \\cdot 99 + %s \\cdot 9$ không chia hết cho $9$" % (a, b),
         "Sai vì $99 \\vdots 9$ và $9 \\vdots 9$ nên $(%s \\cdot 99 + %s \\cdot 9) \\vdots 9$." % (a, b))
    ]
    list_th = [
        ("\\True Số dư của phép chia $%s$ cho $9$ bằng $%s$" % (num, rem9),
         "Do $(%s \\cdot 99 + %s \\cdot 9) \\vdots 9$ nên số dư của $%s$ khi chia cho $9$ bằng số dư của $(%s + %s + %s) = %s$ khi chia cho $9$, tức bằng $%s$." % (a, b, num, a, b, c, s, rem9)),
        ("Số $%s$ chia hết cho $9$" % (num),
         "Sai vì tổng các chữ số $%s$ chia $9$ dư $%s \\neq 0$." % (s, rem9))
    ]
    if rem3 == 0:
        list_vd = [
            ("\\True Số $%s$ chia hết cho $3$ mặc dù không chia hết cho $9$" % (num),
             "Tổng các chữ số là $%s$, chia hết cho $3$ nhưng không chia hết cho $9$." % (s)),
            ("Số $%s$ không chia hết cho $3$" % (num),
             "Sai vì $%s \\vdots 3$ nên $%s \\vdots 3$." % (s, num))
        ]
    else:
        list_vd = [
            ("\\True Số dư của phép chia $%s$ cho $3$ là $%s$" % (num, rem3),
             "Vì $9 \\vdots 3$ nên phần chia hết cho $9$ cũng chia hết cho $3$, suy ra số dư của $%s$ khi chia cho $3$ bằng số dư của $%s$ chia $3$, tức bằng $%s$." % (num, s, rem3)),
            ("Số $%s$ chia hết cho $3$" % (num),
             "Sai vì tổng các chữ số là $%s$ chia $3$ dư $%s \\neq 0$." % (s, rem3))
        ]
    add_9 = 9 - rem9
    list_vdc = [
        ("\\True Cần cộng thêm ít nhất $%s$ vào $%s$ để được một số chia hết cho $9$" % (add_9, num),
         "Vì $%s$ chia $9$ dư $%s$ nên cần cộng thêm $9 - %s = %s$ để được số chia hết cho $9$." % (num, rem9, rem9, add_9)),
        ("Nếu đổi chỗ các chữ số của $%s$ thành $%s$ thì số dư khi chia cho $9$ thay đổi" % (num, c * 100 + b * 10 + a),
         "Sai vì khi đổi chỗ các chữ số, tổng các chữ số vẫn bằng $%s$ nên số dư khi chia cho $9$ vẫn là $%s$." % (s, rem9))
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
